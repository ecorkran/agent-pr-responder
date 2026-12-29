import shutil
from collections.abc import Callable
from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import SubprocessCommandRunner
from agent_pr_responder.workspace.admin_dir import read_admin_dir
from agent_pr_responder.workspace.clone_snapshot import (
    CloneSnapshot,
    capture_clone_snapshot,
    compare_clone_snapshots,
)
from tests.support.git_repos import (
    CloneAndWorktree,
    commit_file,
    git,
    make_clone_and_worktree,
)

RUNNER = SubprocessCommandRunner()


def capture(repos: CloneAndWorktree) -> CloneSnapshot:
    return capture_clone_snapshot(
        RUNNER,
        repos.clone,
        read_admin_dir(repos.worktree, repos.clone),
        repos.worktree,
        repos.clone.parent / "index",
        repos.env,
    )


@pytest.fixture
def repos(tmp_path: Path) -> CloneAndWorktree:
    return make_clone_and_worktree(tmp_path)


def test_unchanged_has_no_difference(repos: CloneAndWorktree) -> None:
    assert compare_clone_snapshots(capture(repos), capture(repos)) == []


def new_ref(repos: CloneAndWorktree) -> None:
    git(repos.clone, "update-ref", "refs/heads/extra", repos.head, env=repos.env)


def changed_config(repos: CloneAndWorktree) -> None:
    git(repos.clone, "config", "filter.x.clean", "touch marker", env=repos.env)


def added_hook(repos: CloneAndWorktree) -> None:
    (repos.clone / "hooks" / "pre-commit").write_text("#!/bin/sh\n")


def added_exclude_line(repos: CloneAndWorktree) -> None:
    exclude = repos.clone / "info" / "exclude"
    exclude.parent.mkdir(exist_ok=True)
    with exclude.open("a") as handle:
        handle.write("secret\n")


def added_objects_info_file(repos: CloneAndWorktree) -> None:
    (repos.clone / "objects" / "info" / "alternates").write_text("/elsewhere\n")


@pytest.mark.parametrize(
    ("change", "name"),
    [
        (new_ref, "refs"),
        (changed_config, "config"),
        (added_hook, "hooks/pre-commit"),
        (added_exclude_line, "info/exclude"),
        (added_objects_info_file, "objects/info/alternates"),
    ],
)
def test_each_change_is_named(
    repos: CloneAndWorktree, change: Callable[[CloneAndWorktree], None], name: str
) -> None:
    before = capture(repos)
    change(repos)
    assert name in compare_clone_snapshots(before, capture(repos))


def test_missing_hooks_directory_is_empty(repos: CloneAndWorktree) -> None:
    shutil.rmtree(repos.clone / "hooks")
    snapshot = capture(repos)
    assert not any(name.startswith("hooks/") for name in snapshot.files)


def test_commit_on_detached_head(repos: CloneAndWorktree) -> None:
    before = capture(repos)
    commit_file(repos.worktree, "new.txt", "new\n", repos.env)
    after = capture(repos)
    assert compare_clone_snapshots(before, after) == ["HEAD"]
    assert compare_clone_snapshots(before, after, include_head=False) == []


def test_config_made_a_directory_is_a_workspace_error(
    repos: CloneAndWorktree,
) -> None:
    (repos.clone / "config").unlink()
    (repos.clone / "config").mkdir()
    with pytest.raises(WorkspaceError, match="config"):
        capture(repos)
