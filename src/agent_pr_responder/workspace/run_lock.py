"""The run lock: one round at a time for one instance (design D3)."""

from __future__ import annotations

import contextlib
import fcntl
import logging
from collections.abc import Generator
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.workspace.file_operations import make_directory
from agent_pr_responder.workspace.run_lock_token import RunLock
from agent_pr_responder.workspace.workspace_paths import lock_path

logger = logging.getLogger(__name__)


@contextlib.contextmanager
def run_lock(state_dir: Path) -> Generator[RunLock]:
    """Hold an exclusive, non-blocking `flock` on the state directory's lock.

    The state directory is made first, with its parents.

    Raises:
        WorkspaceError: the directory or the lock cannot be made, or another
            run holds the lock.
    """
    make_directory(state_dir)
    path = lock_path(state_dir)
    try:
        handle = path.open("a")
    except OSError as error:
        logger.exception("cannot open %s", path)
        raise WorkspaceError(f"cannot open the lock {path}: {error}") from error
    with handle:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            logger.exception("lock %s is held", path)
            raise WorkspaceError(
                f"a run is in progress: another agent-pr-responder holds {path}"
            ) from error
        except OSError as error:
            logger.exception("cannot lock %s", path)
            raise WorkspaceError(f"cannot lock {path}: {error}") from error
        # Closing the file releases the lock, on any exit from the block.
        yield RunLock(path)
