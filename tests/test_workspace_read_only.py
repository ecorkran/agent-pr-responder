"""The workspace removes read-only trees at the end and start of a run (D6)."""

import os
from pathlib import Path

import pytest

from tests.support.workspace_setup import (
    LocalWorkspace,
    local_workspace,
    locked_worktree,
    pull_request,
)

pytestmark = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")

READ_ONLY = 0o555


def read_only_tree(root: Path) -> Path:
    """`root/ro/inner/file`, every directory made read-only."""
    outer = root / "ro"
    inner = outer / "inner"
    inner.mkdir(parents=True)
    (inner / "file").write_text("x")
    inner.chmod(READ_ONLY)
    outer.chmod(READ_ONLY)
    return outer


@pytest.fixture
def local(tmp_path: Path) -> LocalWorkspace:
    return local_workspace(tmp_path)


def open_once(local: LocalWorkspace) -> None:
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert (worktree.path / "file.txt").is_file()


def test_worktree_with_a_read_only_tree_is_removed_at_the_end(
    local: LocalWorkspace,
) -> None:
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        read_only_tree(worktree.path)
    assert not local.paths.worktree.exists()


def test_read_only_leftover_worktree_is_removed_at_the_next_start(
    local: LocalWorkspace,
) -> None:
    leftover = read_only_tree(local.paths.worktree)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert not leftover.exists()
        assert (worktree.path / "file.txt").is_file()


def test_read_only_clone_left_by_a_killed_run_is_made_again(
    local: LocalWorkspace,
) -> None:
    open_once(local)
    leftover = read_only_tree(local.paths.clone)
    local.paths.marker.write_text("")
    open_once(local)
    assert not leftover.exists()
    assert local.paths.clone.is_dir()


def test_read_only_temporary_clone_is_removed_before_cloning(
    local: LocalWorkspace,
) -> None:
    leftover = read_only_tree(local.paths.temporary_clone)
    assert not local.paths.clone.exists()
    open_once(local)
    assert not leftover.exists()
    assert not local.paths.temporary_clone.exists()
