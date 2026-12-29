"""give_tree on a plain machine: the calls it makes, never a switch of owner."""

from __future__ import annotations

import os
import pwd
from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import OsUser, find_os_user
from agent_pr_responder.workspace.give_tree import give_tree


def current_user() -> OsUser:
    user = find_os_user(pwd.getpwuid(os.getuid()).pw_name)
    assert user is not None
    return user


class ChownRecorder:
    """Replaces `os.chown`, recording each path and its `follow_symlinks`."""

    def __init__(self) -> None:
        self.calls: list[tuple[Path, int, int, bool]] = []

    def __call__(
        self, path: str | Path, uid: int, gid: int, *, follow_symlinks: bool = True
    ) -> None:
        self.calls.append((Path(path), uid, gid, follow_symlinks))


@pytest.fixture
def recorder(monkeypatch: pytest.MonkeyPatch) -> ChownRecorder:
    recorded = ChownRecorder()
    monkeypatch.setattr(os, "chown", recorded)
    return recorded


def test_every_entry_is_given_once_without_following_links(
    tmp_path: Path, recorder: ChownRecorder
) -> None:
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "secret").write_text("x", "utf-8")
    root = tmp_path / "tree"
    (root / "dir" / "inner").mkdir(parents=True)
    (root / "dir" / "inner" / "file").write_text("x", "utf-8")
    (root / "file").write_text("x", "utf-8")
    (root / "link-to-file").symlink_to(outside / "secret")
    (root / "link-to-directory").symlink_to(outside)

    user = current_user()
    give_tree(root, user)

    given = [call[0] for call in recorder.calls]
    assert sorted(given) == sorted(
        [
            root,
            root / "dir",
            root / "dir" / "inner",
            root / "dir" / "inner" / "file",
            root / "file",
            root / "link-to-file",
            root / "link-to-directory",
        ]
    )
    assert all(call[1:] == (user.uid, user.gid, False) for call in recorder.calls)
    assert not any(outside in path.parents or path == outside for path in given)


def test_a_root_that_is_a_link_is_given_itself_and_not_descended_into(
    tmp_path: Path, recorder: ChownRecorder
) -> None:
    outside = tmp_path / "outside"
    (outside / "inner").mkdir(parents=True)
    (outside / "inner" / "file").write_text("x", "utf-8")
    root = tmp_path / "tree"
    root.symlink_to(outside)

    user = current_user()
    give_tree(root, user)

    assert recorder.calls == [(root, user.uid, user.gid, False)]


def test_a_link_to_a_directory_is_not_descended_into(
    tmp_path: Path, recorder: ChownRecorder
) -> None:
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "hidden").write_text("x", "utf-8")
    root = tmp_path / "tree"
    root.mkdir()
    (root / "link").symlink_to(outside)
    give_tree(root, current_user())
    assert outside / "hidden" not in [call[0] for call in recorder.calls]
    assert root / "link" / "hidden" not in [call[0] for call in recorder.calls]


def test_a_root_that_does_not_exist_is_a_workspace_error(tmp_path: Path) -> None:
    missing = tmp_path / "gone"
    with pytest.raises(WorkspaceError, match="gone"):
        give_tree(missing, current_user())


def test_an_entry_that_cannot_be_changed_is_a_workspace_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = tmp_path / "tree"
    root.mkdir()
    (root / "file").write_text("x", "utf-8")

    def refuse(path: str | Path, uid: int, gid: int, *, follow_symlinks: bool) -> None:
        if Path(path).name == "file":
            raise PermissionError(1, "Operation not permitted", str(path))

    monkeypatch.setattr(os, "chown", refuse)
    with pytest.raises(WorkspaceError, match="file"):
        give_tree(root, current_user())


def test_the_real_chown_to_the_current_users_own_ids_succeeds(tmp_path: Path) -> None:
    root = tmp_path / "tree"
    (root / "dir").mkdir(parents=True)
    (root / "dir" / "file").write_text("x", "utf-8")
    (root / "link").symlink_to(root / "dir")
    give_tree(root, current_user())
    assert (root / "dir" / "file").read_text("utf-8") == "x"
