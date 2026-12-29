"""Filesystem steps under the state directory; each failure names its path."""

from __future__ import annotations

import logging
import os
import shutil
import stat
from pathlib import Path

from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.errors import WorkspaceError

logger = logging.getLogger(__name__)


def make_directory(path: Path) -> None:
    """Create `path` and its parents."""
    try:
        path.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        logger.exception("cannot create %s", path)
        raise WorkspaceError(f"cannot create {path}: {error}") from error


def remove_tree(path: Path) -> None:
    """Remove a directory and everything in it, when it exists.

    A directory that cannot be removed gets the owner's permissions back on
    every directory in it and is removed once more.
    """
    try:
        if path.is_dir() and not path.is_symlink():
            _remove_directory(path)
        elif path.exists() or path.is_symlink():
            path.unlink()
    except OSError as error:
        logger.exception("cannot remove %s", path)
        raise WorkspaceError(f"cannot remove {path}: {error}") from error


def _remove_directory(path: Path) -> None:
    try:
        shutil.rmtree(path)
    except OSError as error:
        # The retry handles it: a worker can leave directories read-only.
        logger.warning(
            "cannot remove %s, restoring the owner's permissions: %s", path, error
        )
        _restore_owner_permissions(path)
        shutil.rmtree(path)


def _restore_owner_permissions(root: Path) -> None:
    """Give the owner read, write and search on every directory of the tree.

    Top down, so each directory can be listed by the time it is. A symbolic
    link is neither followed nor changed. An error is raised, not skipped.
    """
    pending = [root]
    while pending:
        directory = pending.pop()
        mode = stat.S_IMODE(directory.lstat().st_mode)
        directory.chmod(mode | stat.S_IRWXU)
        with os.scandir(directory) as entries:
            pending.extend(
                Path(entry.path)
                for entry in entries
                if entry.is_dir(follow_symlinks=False)
            )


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
