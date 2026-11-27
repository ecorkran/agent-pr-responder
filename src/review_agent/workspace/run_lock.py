"""The run lock: one round at a time for one instance (design D3)."""

from __future__ import annotations

import contextlib
import fcntl
import logging
from collections.abc import Generator
from pathlib import Path

from review_agent.errors import WorkspaceError

logger = logging.getLogger(__name__)


@contextlib.contextmanager
def run_lock(path: Path) -> Generator[None]:
    """Hold an exclusive, non-blocking `flock` on `path` for the block."""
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
                f"a run is in progress: another review-agent holds {path}"
            ) from error
        except OSError as error:
            logger.exception("cannot lock %s", path)
            raise WorkspaceError(f"cannot lock {path}: {error}") from error
        # Closing the file releases the lock, on any exit from the block.
        yield
