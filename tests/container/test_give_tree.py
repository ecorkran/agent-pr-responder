"""`give_tree` with real users: links are never followed."""

from __future__ import annotations

import os
import stat
from pathlib import Path

from agent_pr_responder.process import OsUser
from agent_pr_responder.workspace.give_tree import give_tree
from tests.container.support import container_workspace
from tests.support.workspace_setup import locked_worktree, pull_request

ROOT_UID = 0
SECRET_MODE = 0o600


def owner_of(path: Path) -> int:
    return path.lstat().st_uid


def test_a_link_to_a_file_of_roots_is_handed_over_and_the_file_is_not(
    worker_user: OsUser, state_parent: Path
) -> None:
    secret = state_parent / "secret.txt"
    secret.write_text("root's\n", encoding="utf-8")
    secret.chmod(SECRET_MODE)
    tree = state_parent / "tree"
    tree.mkdir()
    link = tree / "link"
    link.symlink_to(secret)
    give_tree(tree, worker_user)
    assert (link.lstat().st_uid, link.lstat().st_gid) == (
        worker_user.uid,
        worker_user.gid,
    )
    assert owner_of(secret) == ROOT_UID
    assert stat.S_IMODE(secret.stat().st_mode) == SECRET_MODE


def test_a_link_to_a_directory_outside_changes_nothing_outside(
    worker_user: OsUser, state_parent: Path
) -> None:
    outside = state_parent / "outside"
    outside.mkdir()
    (outside / "inner.txt").write_text("root's\n", encoding="utf-8")
    tree = state_parent / "tree"
    tree.mkdir()
    (tree / "link").symlink_to(outside, target_is_directory=True)
    give_tree(tree, worker_user)
    assert owner_of(tree / "link") == worker_user.uid
    assert owner_of(outside) == ROOT_UID
    assert owner_of(outside / "inner.txt") == ROOT_UID


def test_a_worktree_a_killed_run_left_half_handed_over_is_removed_by_the_next_open(
    worker_user: OsUser, state_parent: Path
) -> None:
    local = container_workspace(state_parent, worker_user)
    leftover = local.paths.worktree
    (leftover / "handed").mkdir(parents=True)
    (leftover / "handed" / "file.txt").write_text("worker's\n", encoding="utf-8")
    (leftover / "kept").mkdir()
    (leftover / "kept" / "file.txt").write_text("root's\n", encoding="utf-8")
    # Half way through `give_tree`: one directory is the worker's and sealed.
    os.chown(leftover / "handed", worker_user.uid, worker_user.gid)
    (leftover / "handed").chmod(0)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert not (worktree.path / "handed").exists()
        assert not (worktree.path / "kept").exists()
        assert (worktree.path / "file.txt").read_text(encoding="utf-8") == "one\n"
        assert owner_of(worktree.path) == worker_user.uid
