"""`remove_tree` on real directories, read-only ones included (slice 103 D6)."""

import os
import stat
from pathlib import Path

import pytest

from review_agent.errors import WorkspaceError
from review_agent.workspace.file_operations import remove_tree

pytestmark = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")

READ_ONLY = 0o555
UNLISTABLE = 0o333
NO_ACCESS = 0o000


def nested_tree(root: Path, outer_mode: int, inner_mode: int) -> Path:
    """`root/outer/inner/file`, with the two directories at the given modes."""
    outer = root / "outer"
    inner = outer / "inner"
    inner.mkdir(parents=True)
    (inner / "file").write_text("x")
    inner.chmod(inner_mode)
    outer.chmod(outer_mode)
    return outer


@pytest.mark.parametrize(
    ("outer_mode", "inner_mode"),
    [(READ_ONLY, READ_ONLY), (UNLISTABLE, NO_ACCESS)],
    ids=["555-over-555", "333-over-000"],
)
def test_removes_nested_directories_without_permissions(
    tmp_path: Path, outer_mode: int, inner_mode: int
) -> None:
    tree = nested_tree(tmp_path, outer_mode, inner_mode)
    remove_tree(tree)
    assert not tree.exists()


def test_link_is_removed_and_its_target_is_untouched(tmp_path: Path) -> None:
    outside = tmp_path / "outside"
    outside.write_text("kept")
    outside.chmod(0o444)
    tree = tmp_path / "tree"
    tree.mkdir()
    (tree / "link").symlink_to(outside)
    tree.chmod(READ_ONLY)
    remove_tree(tree)
    assert not tree.exists()
    assert outside.read_text() == "kept"
    assert stat.S_IMODE(outside.stat().st_mode) == 0o444


def test_link_to_a_directory_is_not_followed(tmp_path: Path) -> None:
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "file").write_text("kept")
    outside.chmod(READ_ONLY)
    tree = tmp_path / "tree"
    tree.mkdir()
    (tree / "link").symlink_to(outside, target_is_directory=True)
    tree.chmod(READ_ONLY)
    remove_tree(tree)
    assert not tree.exists()
    assert (outside / "file").read_text() == "kept"
    assert stat.S_IMODE(outside.stat().st_mode) == READ_ONLY


def test_tree_that_cannot_be_removed_names_the_path(tmp_path: Path) -> None:
    parent = tmp_path / "parent"
    tree = parent / "tree"
    tree.mkdir(parents=True)
    parent.chmod(READ_ONLY)
    try:
        with pytest.raises(WorkspaceError, match=str(tree)):
            remove_tree(tree)
    finally:
        parent.chmod(stat.S_IRWXU)


def test_plain_tree_is_removed(tmp_path: Path) -> None:
    tree = nested_tree(tmp_path, stat.S_IRWXU, stat.S_IRWXU)
    remove_tree(tree)
    assert not tree.exists()


def test_missing_path_is_accepted(tmp_path: Path) -> None:
    remove_tree(tmp_path / "missing")


def test_link_at_the_path_is_removed_alone(tmp_path: Path) -> None:
    target = tmp_path / "target"
    target.mkdir()
    link = tmp_path / "link"
    link.symlink_to(target, target_is_directory=True)
    remove_tree(link)
    assert not link.is_symlink()
    assert target.is_dir()
