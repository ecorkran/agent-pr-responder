from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.workspace.admin_dir import read_admin_dir
from tests.support.git_repos import CloneAndWorktree, make_clone_and_worktree


@pytest.fixture
def repos(tmp_path: Path) -> CloneAndWorktree:
    return make_clone_and_worktree(tmp_path)


def write_git_file(repos: CloneAndWorktree, text: str) -> None:
    (repos.worktree / ".git").write_text(text, encoding="utf-8")


def test_real_worktree_gives_the_resolved_directory(repos: CloneAndWorktree) -> None:
    expected = (repos.clone / "worktrees" / repos.worktree.name).resolve()
    assert read_admin_dir(repos.worktree, repos.clone) == expected


def test_surrounding_whitespace_is_accepted(repos: CloneAndWorktree) -> None:
    named = repos.clone / "worktrees" / "worktree"
    write_git_file(repos, f"  gitdir:   {named}  \n\n")
    assert read_admin_dir(repos.worktree, repos.clone) == named.resolve()


@pytest.mark.parametrize("relative", ["elsewhere", "worktrees", "worktrees/a/b"])
def test_directory_outside_the_clones_worktrees(
    repos: CloneAndWorktree, relative: str
) -> None:
    write_git_file(repos, f"gitdir: {repos.clone / relative}\n")
    with pytest.raises(WorkspaceError, match="not inside"):
        read_admin_dir(repos.worktree, repos.clone)


def test_parent_steps_are_resolved(repos: CloneAndWorktree) -> None:
    write_git_file(repos, f"gitdir: {repos.clone}/worktrees/../../elsewhere\n")
    with pytest.raises(WorkspaceError, match="not inside"):
        read_admin_dir(repos.worktree, repos.clone)


def test_file_without_the_prefix(repos: CloneAndWorktree) -> None:
    write_git_file(repos, "nothing here\n")
    with pytest.raises(WorkspaceError, match="gitdir:"):
        read_admin_dir(repos.worktree, repos.clone)


def test_missing_git_file(repos: CloneAndWorktree) -> None:
    (repos.worktree / ".git").unlink()
    with pytest.raises(WorkspaceError, match="cannot read"):
        read_admin_dir(repos.worktree, repos.clone)
