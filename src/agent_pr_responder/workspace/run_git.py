"""Run one git call for the workspace; every failure is a WorkspaceError."""

from __future__ import annotations

import logging
from collections.abc import Mapping, Sequence
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import RUNNER_ERRORS, CommandResult, CommandRunner
from agent_pr_responder.workspace.build_git_args import build_git_args

logger = logging.getLogger(__name__)


def run_git_result(
    runner: CommandRunner,
    arguments: Sequence[str],
    *,
    cwd: Path,
    env: Mapping[str, str],
    repository_env: Mapping[str, str],
    timeout: float,
) -> CommandResult:
    """Run git and return its result whatever the exit code.

    `repository_env` names the repository and is set over `env`.

    Raises:
        WorkspaceError: the runner failed (not started, timed out, output not
            UTF-8, working directory gone).
    """
    argv = build_git_args(arguments)
    try:
        return runner.run(argv, timeout=timeout, env={**env, **repository_env}, cwd=cwd)
    except RUNNER_ERRORS as error:
        logger.exception("git %s failed in %s", " ".join(arguments), cwd)
        raise WorkspaceError(f"git {' '.join(arguments)} in {cwd}: {error}") from error


def run_git(
    runner: CommandRunner,
    arguments: Sequence[str],
    *,
    cwd: Path,
    env: Mapping[str, str],
    repository_env: Mapping[str, str],
    timeout: float,
) -> str:
    """Run git and return its stdout.

    Raises:
        WorkspaceError: the runner failed or git exited non-zero (with its stderr).
    """
    result = run_git_result(
        runner,
        arguments,
        cwd=cwd,
        env=env,
        repository_env=repository_env,
        timeout=timeout,
    )
    if result.returncode != 0:
        raise WorkspaceError(
            f"git {' '.join(arguments)} in {cwd} exited {result.returncode}: "
            f"{result.stderr.strip()}"
        )
    return result.stdout
