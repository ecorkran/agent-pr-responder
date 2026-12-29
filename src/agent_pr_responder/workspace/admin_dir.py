"""Where a worktree's administrative directory is, read without git (D4)."""

from __future__ import annotations

import logging
from pathlib import Path

from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.errors import WorkspaceError

logger = logging.getLogger(__name__)

GIT_FILE = ".git"
GITDIR_PREFIX = "gitdir:"
ADMIN_PARENT = "worktrees"


def read_admin_dir(worktree: Path, clone: Path) -> Path:
    """The resolved directory the worktree's `.git` file names.

    Call it directly after `git worktree add`, before anything else runs in the
    worktree.

    Raises:
        WorkspaceError: the file cannot be read, names no directory, or names
            one outside the clone's `worktrees` directory.
    """
    git_file = worktree / GIT_FILE
    try:
        text = git_file.read_text(encoding=TEXT_ENCODING).strip()
    except (OSError, UnicodeDecodeError) as error:
        logger.exception("cannot read %s", git_file)
        raise WorkspaceError(f"cannot read {git_file}: {error}") from error
    if not text.startswith(GITDIR_PREFIX):
        raise WorkspaceError(f"{git_file} does not start with {GITDIR_PREFIX}")
    named = text.removeprefix(GITDIR_PREFIX).strip()
    try:
        admin_dir = (worktree / named).resolve()
        parent = (clone / ADMIN_PARENT).resolve()
    except (OSError, ValueError) as error:
        logger.exception("cannot resolve the directory named by %s", git_file)
        raise WorkspaceError(
            f"cannot resolve the directory named by {git_file}: {error}"
        ) from error
    if admin_dir.parent != parent:
        raise WorkspaceError(
            f"{git_file} names {admin_dir}, which is not inside {parent}"
        )
    return admin_dir
