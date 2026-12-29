"""The environment that names a git call's repository (slice 102 design, D4).

With these set, git reads neither a `.git` file nor any `commondir` to find its
repository.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from types import MappingProxyType

GIT_DIR_VARIABLE = "GIT_DIR"
GIT_COMMON_DIR_VARIABLE = "GIT_COMMON_DIR"
GIT_WORK_TREE_VARIABLE = "GIT_WORK_TREE"
GIT_INDEX_FILE_VARIABLE = "GIT_INDEX_FILE"

# For the calls that have no repository: `clone`, `--version`, `config --global`.
NO_REPOSITORY: Mapping[str, str] = MappingProxyType({})


def clone_repository_env(clone: Path) -> dict[str, str]:
    """The overlay for a call on the bare clone."""
    return {
        GIT_DIR_VARIABLE: str(clone),
        GIT_COMMON_DIR_VARIABLE: str(clone),
    }


def worktree_repository_env(
    admin_dir: Path, clone: Path, worktree: Path, index: Path
) -> dict[str, str]:
    """The overlay for a call on a worktree, with agent-pr-responder's own index."""
    return {
        GIT_DIR_VARIABLE: str(admin_dir),
        GIT_COMMON_DIR_VARIABLE: str(clone),
        GIT_WORK_TREE_VARIABLE: str(worktree),
        GIT_INDEX_FILE_VARIABLE: str(index),
    }
