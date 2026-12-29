"""The four attacks of slice 102 design D4, on a real clone and worktree.

Each plants something git would read if it discovered its repository, then shows
that agent-pr-responder's tree id is that of an untouched worktree.
"""

from pathlib import Path

import pytest

from agent_pr_responder.workspace import Worktree
from tests.support.git_repos import CloneAndWorktree, git
from tests.support.round_setup import real_worktree
from tests.support.workspace_setup import (
    local_workspace,
    locked_worktree,
    pull_request,
)

CHANGED = {"file.txt": "changed\n", ".gitattributes": "* filter=planted\n"}


def write_changes(directory: Path) -> None:
    for name, text in CHANGED.items():
        (directory / name).write_text(text, encoding="utf-8")


def untouched_tree(tmp_path: Path) -> str:
    """The tree of a worktree nobody tampered with, holding the same files."""
    directory = tmp_path / "untouched"
    directory.mkdir()
    worktree, _ = real_worktree(directory)
    write_changes(worktree.path)
    return worktree.tree_id()


def planted_repository(tmp_path: Path, source: Path, marker: Path) -> Path:
    """A copy of `source` whose configuration runs a filter that makes `marker`."""
    planted = tmp_path / "planted.git"
    git(tmp_path, "clone", "-q", "--bare", str(source), str(planted))
    git(planted, "config", "filter.planted.clean", f"touch '{marker}'; cat")
    git(planted, "config", "core.bare", "false")
    return planted


@pytest.fixture
def setup(tmp_path: Path) -> tuple[Worktree, CloneAndWorktree, Path]:
    directory = tmp_path / "attacked"
    directory.mkdir()
    worktree, repos = real_worktree(directory)
    write_changes(worktree.path)
    return worktree, repos, tmp_path / "filter-ran"


def assert_filter_would_run(repos: CloneAndWorktree, marker: Path) -> None:
    """The control: a git that discovers its repository does run the filter."""
    (repos.worktree / "file.txt").write_text("changed again\n", encoding="utf-8")
    git(repos.worktree, "add", "--all", env=repos.env)
    assert marker.exists()


def test_rewritten_git_file(
    tmp_path: Path, setup: tuple[Worktree, CloneAndWorktree, Path]
) -> None:
    worktree, repos, marker = setup
    planted = planted_repository(tmp_path, repos.clone, marker)
    (worktree.path / ".git").write_text(f"gitdir: {planted}\n", encoding="utf-8")
    assert worktree.tree_id() == untouched_tree(tmp_path)
    assert not marker.exists()
    assert_filter_would_run(repos, marker)


def test_commondir_in_the_administrative_directory(
    tmp_path: Path, setup: tuple[Worktree, CloneAndWorktree, Path]
) -> None:
    worktree, repos, marker = setup
    planted = planted_repository(tmp_path, repos.clone, marker)
    (worktree.admin_dir / "commondir").write_text(f"{planted}\n", encoding="utf-8")
    assert worktree.tree_id() == untouched_tree(tmp_path)
    assert not marker.exists()
    assert_filter_would_run(repos, marker)


def test_commondir_at_the_clones_root(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    head = pull_request(local.head)
    with locked_worktree(local.workspace, head):
        pass
    marker = tmp_path / "filter-ran"
    planted = planted_repository(tmp_path, local.paths.clone, marker)
    # A `rev-parse` that read this would look for the fetched ref here.
    git(planted, "remote", "set-url", "origin", str(tmp_path / "absent"))
    (local.paths.clone / "commondir").write_text(f"{planted}\n", encoding="utf-8")
    with locked_worktree(local.workspace, head) as worktree:
        write_changes(worktree.path)
        assert worktree.tree_id() == untouched_tree(tmp_path)
    assert not marker.exists()
    # The control: without the overlay, git reads the planted configuration.
    url = git(local.paths.clone, "config", "--get", "remote.origin.url", env=local.env)
    assert url.strip() == str(tmp_path / "absent")


def test_swapped_index_entry_flagged_skip_worktree(
    tmp_path: Path, setup: tuple[Worktree, CloneAndWorktree, Path]
) -> None:
    worktree, repos, _ = setup
    swapped = tmp_path / "swapped"
    swapped.write_text("never checked\n", encoding="utf-8")
    env = repos.env
    blob = git(repos.worktree, "hash-object", "-w", str(swapped), env=env).strip()
    entry = f"100644,{blob},file.txt"
    git(repos.worktree, "update-index", "--cacheinfo", entry, env=env)
    git(repos.worktree, "update-index", "--skip-worktree", "file.txt", env=env)
    tree = worktree.tree_id()
    assert tree == untouched_tree(tmp_path)
    assert git(repos.clone, "show", f"{tree}:file.txt", env=env) == "changed\n"
    # The control: the administrative index would commit the swapped content.
    git(repos.worktree, "add", "--all", env=env)
    admin_tree = git(repos.worktree, "write-tree", env=env).strip()
    assert git(repos.clone, "show", f"{admin_tree}:file.txt", env=env) == (
        "never checked\n"
    )
