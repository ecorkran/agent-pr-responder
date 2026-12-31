"""Remove what the worker user left where everybody may write (slice 110, D10).

It is always done by a child that runs as that user and never by root: the child
can remove the user's own files and nothing else.
"""

from __future__ import annotations

import logging
import os
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import RUNNER_ERRORS, CommandRunner, OsUser, stderr_tail
from agent_pr_responder.worker_user.constants import (
    REMOVE_OPEN_FILES_MODULE,
    ROOT_UID,
    WORKER_USER_CHILD_TIMEOUT_SECONDS,
)

logger = logging.getLogger(__name__)

# Where every user may write on a Linux system, whatever `TMPDIR` says.
OPEN_DIRECTORIES = ("/tmp", "/var/tmp", "/dev/shm", "/run/lock")


def remove_open_files(
    runner: CommandRunner, user: OsUser, env: Mapping[str, str]
) -> None:
    """Run the child, as `user`, once the user's processes are ended.

    Raises:
        WorkspaceError: the child could not run, or something stayed.
    """
    argv = [sys.executable, "-I", "-m", REMOVE_OPEN_FILES_MODULE, *OPEN_DIRECTORIES]
    try:
        result = runner.run(
            argv, timeout=WORKER_USER_CHILD_TIMEOUT_SECONDS, env=env, run_as=user
        )
    except RUNNER_ERRORS as error:
        logger.exception("cannot remove the files of %s", user.name)
        raise WorkspaceError(
            f"cannot remove the files of {user.name}: {error}"
        ) from error
    if result.returncode != 0:
        raise WorkspaceError(
            f"removing the files of {user.name} exited {result.returncode}; "
            f"its stderr ends:\n{stderr_tail(result)}"
        )


def main(directories: Sequence[str]) -> int:
    """The child: remove this user's own entries of each directory.

    Refuses as root, whose files are not a worker's.
    """
    # Not at the top: the workspace package imports this module.
    from agent_pr_responder.workspace.file_operations import remove_tree

    if os.geteuid() == ROOT_UID:
        print("refusing to remove files as root", file=sys.stderr)
        return 1
    for name in directories:
        directory = Path(name)
        if not directory.is_dir():
            # Not every system has each of them.
            continue
        for entry in list(directory.iterdir()):
            if entry.lstat().st_uid == os.geteuid():
                remove_tree(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
