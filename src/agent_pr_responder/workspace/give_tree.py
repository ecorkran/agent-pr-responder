"""Hand a tree to another user without following a symbolic link (design D5)."""

from __future__ import annotations

import logging
import os
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import OsUser

logger = logging.getLogger(__name__)


def give_tree(root: Path, user: OsUser) -> None:
    """Make `user` and its group own `root` and every entry under it.

    A link is changed itself and never followed, and a link to a directory is
    not descended into, the root included: a pull request can hold a link to a
    sign-in, and following it would hand the sign-in over.

    Raises:
        WorkspaceError: any path cannot be examined or changed; it names the path.
    """
    try:
        _give(root, user)
        if root.is_symlink():
            return
        for directory, directory_names, file_names in os.walk(
            root, followlinks=False, onerror=_raise
        ):
            for name in (*directory_names, *file_names):
                _give(Path(directory) / name, user)
    except OSError as error:
        path = error.filename if error.filename is not None else root
        logger.exception("cannot give %s to %s", path, user.name)
        raise WorkspaceError(f"cannot give {path} to {user.name}: {error}") from error


def _give(path: Path, user: OsUser) -> None:
    os.chown(path, user.uid, user.gid, follow_symlinks=False)


def _raise(error: OSError) -> None:
    """`os.walk` skips errors unless given a handler that raises."""
    raise error
