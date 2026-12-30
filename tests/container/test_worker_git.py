"""The worker user's own git, and root's git over what the worker wrote."""

from __future__ import annotations

import shutil
from collections.abc import Generator
from pathlib import Path

import pytest

from agent_pr_responder.process import OsUser
from agent_pr_responder.workspace import Worktree
from agent_pr_responder.workspace.clone_snapshot import compare_clone_snapshots
from tests.container.support import container_workspace
from tests.support.git_repos import git
from tests.support.workspace_setup import LocalWorkspace, locked_worktree, pull_request

AWKWARD_NAME = 'a b"c\\d#e'
WORKER_GIT_TIMEOUT_SECONDS = 30
IGNORED_FILE = "ignored.txt"
EXPANDED_FILE = "expanded.txt"
# `ident` makes git rewrite `$Id: ...$` to `$Id$` when it adds the file.
EXPANDED_BYTES = "$Id: bytes the worker wrote $\n"


def worker_run(worktree: Worktree, *argv: str) -> tuple[int, str, str]:
    result = worktree.run(list(argv), timeout=WORKER_GIT_TIMEOUT_SECONDS)
    return result.returncode, result.stdout, result.stderr


def edit_file_as_worker(worktree: Worktree) -> None:
    returncode, _, stderr = worker_run(
        worktree, "sh", "-c", "echo two > file.txt && echo new > added.txt"
    )
    assert returncode == 0, stderr


def check_git_reads_changes(local: LocalWorkspace) -> None:
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        edit_file_as_worker(worktree)
        returncode, diff, stderr = worker_run(worktree, "git", "diff")
        assert returncode == 0, stderr
        assert "-one" in diff
        assert "+two" in diff
        returncode, status, stderr = worker_run(worktree, "git", "status", "--short")
        assert returncode == 0, stderr
        assert "M file.txt" in status
        assert "?? added.txt" in status


def test_the_worker_can_diff_and_status_a_handed_over_worktree(
    worker_user: OsUser, state_parent: Path
) -> None:
    check_git_reads_changes(container_workspace(state_parent, worker_user))


def test_the_worker_can_diff_under_a_path_that_needs_quoting(
    worker_user: OsUser, state_parent: Path
) -> None:
    awkward = state_parent / AWKWARD_NAME
    awkward.mkdir()
    awkward.chmod(state_parent.stat().st_mode)
    check_git_reads_changes(container_workspace(awkward, worker_user))


def test_the_workers_commit_fails_and_the_clone_is_unchanged(
    worker_user: OsUser, state_parent: Path
) -> None:
    local = container_workspace(state_parent, worker_user)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        before = worktree.clone_snapshot()
        # The identity is given, so the failure below is not a missing identity.
        returncode, _, stderr = worker_run(
            worktree,
            "git",
            "-c",
            "user.name=worker",
            "-c",
            "user.email=worker@example.invalid",
            "commit",
            "--allow-empty",
            "-m",
            "by the worker",
        )
        assert returncode != 0
        assert "Permission denied" in stderr
        assert compare_clone_snapshots(before, worktree.clone_snapshot()) == []


@pytest.fixture
def worker_home_git_files(worker_user: OsUser) -> Generator[Path]:
    """`.config/git/ignore` and `attributes` in the worker user's home."""
    git_dir = worker_user.home / ".config" / "git"
    shutil.rmtree(git_dir, ignore_errors=True)
    git_dir.mkdir(parents=True)
    (git_dir / "ignore").write_text(f"{IGNORED_FILE}\n", encoding="utf-8")
    (git_dir / "attributes").write_text(f"{EXPANDED_FILE} ident\n", encoding="utf-8")
    try:
        yield git_dir
    finally:
        shutil.rmtree(git_dir, ignore_errors=True)


def test_roots_git_reads_nothing_from_the_workers_home(
    worker_user: OsUser, state_parent: Path, worker_home_git_files: Path
) -> None:
    local = container_workspace(state_parent, worker_user)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        for name, text in (
            (IGNORED_FILE, "ignored\n"),
            (EXPANDED_FILE, EXPANDED_BYTES),
        ):
            result = worktree.run(
                ["sh", "-c", f"cat > {name}"],
                timeout=WORKER_GIT_TIMEOUT_SECONDS,
                stdin_text=text,
            )
            assert result.returncode == 0, result.stderr
        tree = worktree.tree_id()
    names = git(local.paths.clone, "ls-tree", "--name-only", tree, env=local.env)
    assert IGNORED_FILE in names.splitlines()
    blob = git(
        local.paths.clone, "cat-file", "blob", f"{tree}:{EXPANDED_FILE}", env=local.env
    )
    assert blob == EXPANDED_BYTES


@pytest.mark.parametrize("name", ["gitconfig", "index", "gh/hosts.yml", "new.txt"])
def test_the_worker_cannot_write_its_jobs_directory(
    worker_user: OsUser, state_parent: Path, name: str
) -> None:
    """Root's git reads what lies there, so a worker's edit could run a command."""
    local = container_workspace(state_parent, worker_user)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        worktree.tree_id()
        target = local.paths.job.directory / name
        before = target.read_bytes() if target.exists() else None

        returncode, _, stderr = worker_run(
            worktree, "sh", "-c", 'echo x >> "$1"', "sh", str(target)
        )

        assert returncode != 0
        assert "Permission denied" in stderr
        assert (target.read_bytes() if target.exists() else None) == before


def test_one_persons_worker_reads_its_own_sign_in_in_every_job(
    worker_user: OsUser, state_parent: Path
) -> None:
    """The model's sign-in lies in the worker's home, on a volume that stays."""
    sign_in = worker_user.home / "sign-in-of-a-test"
    sign_in.write_text("signed in\n", encoding="utf-8")
    local = container_workspace(state_parent, worker_user)
    try:
        for _ in range(2):
            with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
                result = worktree.run(
                    ["sh", "-c", f'cat "$HOME/{sign_in.name}"'],
                    timeout=WORKER_GIT_TIMEOUT_SECONDS,
                    with_model_env=True,
                )
                assert (result.returncode, result.stdout) == (0, "signed in\n")
    finally:
        sign_in.unlink()
