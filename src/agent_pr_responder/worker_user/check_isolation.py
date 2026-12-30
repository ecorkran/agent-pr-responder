"""Prove the worker user cannot reach the sign-ins (design D7)."""

from __future__ import annotations

import logging
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path

from pydantic import ValidationError

from agent_pr_responder.errors import IsolationError
from agent_pr_responder.process import (
    RUNNER_ERRORS,
    CommandResult,
    CommandRunner,
    OsUser,
    stderr_tail,
)
from agent_pr_responder.worker_user.access_probe import (
    PathAccess,
    ProbeAnswer,
    ProbeRequest,
)
from agent_pr_responder.worker_user.constants import (
    ACCESS_PROBE_MODULE,
    WORKER_USER_CHILD_TIMEOUT_SECONDS,
)

logger = logging.getLogger(__name__)


def check_worker_isolation(
    runner: CommandRunner,
    user: OsUser,
    env: Mapping[str, str],
    hidden: Sequence[Path],
    shared: Sequence[Path],
) -> None:
    """Run the probe as `user` and refuse any reach it must not have.

    A `hidden` path must give no access at all. A `shared` path must be
    enterable and not writable. Neither may sit under a directory `user` can
    write, where it could move the path aside and put its own in its place.

    Raises:
        IsolationError: a path is reached wrongly, or the probe did not answer.
    """
    asked = [str(path) for path in (*hidden, *shared)]
    answer = _run_probe(runner, user, env, asked)
    by_path = {access.path: access for access in answer.paths}
    for path in hidden:
        _check_hidden(user, by_path[str(path)])
    for path in shared:
        _check_shared(user, by_path[str(path)])


def _run_probe(
    runner: CommandRunner, user: OsUser, env: Mapping[str, str], asked: list[str]
) -> ProbeAnswer:
    argv = [sys.executable, "-I", "-m", ACCESS_PROBE_MODULE]
    try:
        result = runner.run(
            argv,
            timeout=WORKER_USER_CHILD_TIMEOUT_SECONDS,
            env=env,
            stdin_text=ProbeRequest(paths=asked).model_dump_json(),
            run_as=user,
        )
    except RUNNER_ERRORS as error:
        logger.exception("the access probe could not run as %s", user.name)
        raise IsolationError(
            f"the access probe could not run as {user.name}: {error}"
        ) from error
    return _read_answer(result, user, asked)


def _read_answer(result: CommandResult, user: OsUser, asked: list[str]) -> ProbeAnswer:
    if result.returncode != 0:
        raise IsolationError(
            f"the access probe as {user.name} exited {result.returncode}; "
            f"its stderr ends:\n{stderr_tail(result)}"
        )
    try:
        answer = ProbeAnswer.model_validate_json(result.stdout)
    except ValidationError as error:
        logger.exception("the access probe's answer is not valid")
        raise IsolationError(
            f"the access probe's answer is not valid; its stderr ends:\n"
            f"{stderr_tail(result)}"
        ) from error
    if sorted(access.path for access in answer.paths) != sorted(asked):
        raise IsolationError(
            "the access probe did not answer the paths asked; its stderr ends:\n"
            f"{stderr_tail(result)}"
        )
    return answer


def _check_hidden(user: OsUser, access: PathAccess) -> None:
    abilities = _abilities(access)
    if abilities:
        raise IsolationError(
            f"{user.name} can {abilities} {access.path}, which holds a sign-in: "
            "mount it under /root, which only root can enter"
        )


def _check_shared(user: OsUser, access: PathAccess) -> None:
    if not access.enterable:
        raise IsolationError(
            f"{user.name} cannot enter {access.path}, so it could not use its "
            "worktree: keep the state directory outside /root"
        )
    if access.writable:
        raise IsolationError(
            f"{user.name} can write {access.path}, which only "
            "agent-pr-responder may change: mount the state directory from a volume "
            "that keeps its owner"
        )
    if access.replaceable:
        raise IsolationError(
            f"{user.name} can replace {access.path}, which only "
            "agent-pr-responder may change, because it can write a directory above "
            "it: keep the state directory under directories only root can write"
        )


def _abilities(access: PathAccess) -> str:
    """The access in words: `read`, `write`, `enter` and `replace`, joined."""
    words = [
        word
        for word, allowed in (
            ("read", access.readable),
            ("write", access.writable),
            ("enter", access.enterable),
            ("replace", access.replaceable),
        )
        if allowed
    ]
    return " and ".join(words)
