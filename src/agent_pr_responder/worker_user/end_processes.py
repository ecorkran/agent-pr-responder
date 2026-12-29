"""End every process of the worker user (design D6)."""

from __future__ import annotations

import logging
import os
import signal
import sys
from collections.abc import Mapping

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import RUNNER_ERRORS, CommandRunner, OsUser, stderr_tail
from agent_pr_responder.worker_user.constants import (
    END_PROCESSES_MODULE,
    ROOT_UID,
    WORKER_USER_CHILD_TIMEOUT_SECONDS,
)

logger = logging.getLogger(__name__)

ALL_PROCESSES = -1


def end_worker_processes(
    runner: CommandRunner, user: OsUser, env: Mapping[str, str]
) -> None:
    """Run the child that kills every process `user` may signal, as `user`.

    Reaches a process that left its group with `setsid`, which the runner's
    group kill does not.

    Raises:
        WorkspaceError: the child could not run, timed out, or exited non-zero.
    """
    argv = [sys.executable, "-I", "-m", END_PROCESSES_MODULE]
    try:
        result = runner.run(
            argv,
            timeout=WORKER_USER_CHILD_TIMEOUT_SECONDS,
            env=env,
            run_as=user,
        )
    except RUNNER_ERRORS as error:
        logger.exception("cannot end the processes of %s", user.name)
        raise WorkspaceError(
            f"cannot end the processes of {user.name}: {error}"
        ) from error
    if result.returncode != 0:
        raise WorkspaceError(
            f"ending the processes of {user.name} exited {result.returncode}; "
            f"its stderr ends:\n{stderr_tail(result)}"
        )


def main() -> int:
    """The child: send SIGKILL to every process this user may signal.

    Refuses as root: `kill(-1)` from root would end the container's processes.
    """
    if os.geteuid() == ROOT_UID:
        print("refusing to end every process as root", file=sys.stderr)
        return 1
    try:
        os.kill(ALL_PROCESSES, signal.SIGKILL)
    except ProcessLookupError:
        # No process of this user exists, which is the state this call wants.
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
