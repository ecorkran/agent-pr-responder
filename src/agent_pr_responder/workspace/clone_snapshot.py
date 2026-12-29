"""What of the clone a worker or command must not change (design D8)."""

from __future__ import annotations

import logging
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.workspace.constants import GIT_LOCAL_TIMEOUT_SECONDS
from agent_pr_responder.workspace.repository_env import (
    clone_repository_env,
    worktree_repository_env,
)
from agent_pr_responder.workspace.run_git import run_git

logger = logging.getLogger(__name__)

WATCHED_DIRECTORIES = ("hooks", "info", "objects/info")
CONFIG_FILE = "config"
DETACHED_HEAD_NAME = "HEAD"


@dataclass(frozen=True)
class CloneSnapshot:
    """The worktree's head, the clone's refs, config and watched files."""

    head: str
    detached: bool
    refs: str
    config: bytes
    files: Mapping[str, bytes]


def capture_clone_snapshot(
    runner: CommandRunner,
    clone_path: Path,
    admin_dir: Path,
    worktree_path: Path,
    index_path: Path,
    env: Mapping[str, str],
) -> CloneSnapshot:
    """Read the files first, then the git parts, with the isolated environment.

    The worktree's `HEAD` is read through `admin_dir`, never its `.git` file.

    Raises:
        WorkspaceError: a file cannot be read or a git call fails.
    """
    config = _read_bytes(clone_path / CONFIG_FILE)
    files: dict[str, bytes] = {}
    for directory in WATCHED_DIRECTORIES:
        files.update(_read_directory(clone_path, directory))

    def git(arguments: list[str], cwd: Path, repository_env: Mapping[str, str]) -> str:
        return run_git(
            runner,
            arguments,
            cwd=cwd,
            env=env,
            repository_env=repository_env,
            timeout=GIT_LOCAL_TIMEOUT_SECONDS,
        )

    on_worktree = worktree_repository_env(
        admin_dir, clone_path, worktree_path, index_path
    )
    head = git(["rev-parse", "HEAD"], worktree_path, on_worktree).strip()
    symbolic = git(
        ["rev-parse", "--symbolic-full-name", "HEAD"], worktree_path, on_worktree
    )
    refs = git(
        ["for-each-ref", "--format=%(objectname) %(refname)"],
        clone_path,
        clone_repository_env(clone_path),
    )
    return CloneSnapshot(
        head=head,
        detached=symbolic.strip() == DETACHED_HEAD_NAME,
        refs=refs,
        config=config,
        files=files,
    )


def compare_clone_snapshots(
    before: CloneSnapshot, after: CloneSnapshot, *, include_head: bool = True
) -> list[str]:
    """Name each part that differs; `include_head=False` leaves out the head."""
    changed: list[str] = []
    if include_head and before.head != after.head:
        changed.append("HEAD")
    if include_head and before.detached != after.detached:
        changed.append("HEAD detached")
    if before.refs != after.refs:
        changed.append("refs")
    if before.config != after.config:
        changed.append(CONFIG_FILE)
    for name in sorted(set(before.files) | set(after.files)):
        if before.files.get(name) != after.files.get(name):
            changed.append(name)
    return changed


def _read_bytes(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError as error:
        logger.exception("cannot read %s", path)
        raise WorkspaceError(f"cannot read {path}: {error}") from error


def _read_directory(clone_path: Path, directory: str) -> dict[str, bytes]:
    """Every file under the directory, keyed by its path in the clone."""
    root = clone_path / directory
    try:
        if not root.exists():
            return {}
        paths = sorted(root.rglob("*"))
    except OSError as error:
        logger.exception("cannot list %s", root)
        raise WorkspaceError(f"cannot list {root}: {error}") from error
    return {
        path.relative_to(clone_path).as_posix(): _read_bytes(path)
        for path in paths
        if not path.is_dir()
    }
