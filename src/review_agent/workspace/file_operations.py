"""Filesystem steps under the state directory; each failure names its path."""

from __future__ import annotations

import logging
import shutil
from pathlib import Path

from review_agent.encoding import TEXT_ENCODING
from review_agent.errors import WorkspaceError

logger = logging.getLogger(__name__)


def make_directory(path: Path) -> None:
    """Create `path` and its parents."""
    try:
        path.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        logger.exception("cannot create %s", path)
        raise WorkspaceError(f"cannot create {path}: {error}") from error


def remove_tree(path: Path) -> None:
    """Remove a directory and everything in it, when it exists."""
    try:
        if path.is_dir() and not path.is_symlink():
            shutil.rmtree(path)
        elif path.exists() or path.is_symlink():
            path.unlink()
    except OSError as error:
        logger.exception("cannot remove %s", path)
        raise WorkspaceError(f"cannot remove {path}: {error}") from error


def write_file(path: Path, text: str) -> None:
    """Write a small file."""
    try:
        path.write_text(text, encoding=TEXT_ENCODING)
    except OSError as error:
        logger.exception("cannot write %s", path)
        raise WorkspaceError(f"cannot write {path}: {error}") from error


def remove_file(path: Path) -> None:
    """Remove a file, when it exists."""
    try:
        path.unlink(missing_ok=True)
    except OSError as error:
        logger.exception("cannot remove %s", path)
        raise WorkspaceError(f"cannot remove {path}: {error}") from error


def rename(source: Path, target: Path) -> None:
    """Rename `source` to `target`."""
    try:
        source.rename(target)
    except OSError as error:
        logger.exception("cannot rename %s to %s", source, target)
        raise WorkspaceError(f"cannot rename {source} to {target}: {error}") from error


def exists(path: Path) -> bool:
    """Whether anything is at `path`."""
    try:
        return path.exists() or path.is_symlink()
    except OSError as error:
        logger.exception("cannot read %s", path)
        raise WorkspaceError(f"cannot read {path}: {error}") from error
