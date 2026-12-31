import os
import shutil
from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.workspace.repository_env import clone_repository_env
from tests.support.git_repos import commit_file, git
from tests.support.recording_runner import RecordingRunner, git_subcommand
from tests.support.replaying_runner import RecordedCall
from tests.support.workspace_setup import (
    LocalWorkspace,
    local_workspace,
    locked_worktree,
    pull_request,
)

NETWORK = {"clone", "fetch"}
HOOK_SETTINGS = [f"core.hooksPath={os.devnull}", "core.fsmonitor=false"]


def run_once(local: LocalWorkspace, head: str | None = None) -> None:
    with locked_worktree(local.workspace, pull_request(head or local.head)):
        pass


def test_first_run_clones_and_second_refreshes(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    run_once(local)
    assert (local.paths.clone / "HEAD").is_file()
    new_head = commit_file(local.origin, "file.txt", "two\n", local.env)
    git(local.origin, "update-ref", "refs/pull/1/head", new_head, env=local.env)
    with locked_worktree(local.workspace, pull_request(new_head)) as worktree:
        assert (
            git(worktree.path, "rev-parse", "HEAD", env=local.env).strip() == new_head
        )


def test_leftover_temporary_clone_is_removed(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    local.paths.temporary_clone.mkdir(parents=True)
    (local.paths.temporary_clone / "junk").write_text("x")
    run_once(local)
    assert not local.paths.temporary_clone.exists()
    assert (local.paths.clone / "HEAD").is_file()


def test_failed_fetch_names_the_clone(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    run_once(local)
    shutil.rmtree(local.origin)
    with pytest.raises(WorkspaceError, match="can be deleted") as raised:
        run_once(local)
    assert str(local.paths.clone) in str(raised.value)


def test_head_that_does_not_match_asks_to_run_again(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with pytest.raises(WorkspaceError, match="run again"):
        run_once(local, head="0" * 40)


def plant_ref(local: LocalWorkspace) -> None:
    git(
        local.paths.clone, "update-ref", "refs/heads/planted", local.head, env=local.env
    )


def planted_ref_exists(local: LocalWorkspace) -> bool:
    refs = git(local.paths.clone, "for-each-ref", "refs/heads/planted", env=local.env)
    return bool(refs.strip())


def test_marker_at_start_remakes_the_clone(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    run_once(local)
    plant_ref(local)
    local.paths.marker.write_text("")
    with locked_worktree(local.workspace, pull_request(local.head)):
        assert not planted_ref_exists(local)


def test_marker_exists_during_clone_and_fetch(tmp_path: Path) -> None:
    seen: list[str] = []
    saved_marker = tmp_path / "saved-marker"

    def check_marker(call: RecordedCall) -> None:
        if call.argv[0] == "git" and git_subcommand(call) in NETWORK:
            assert local.paths.marker.exists(), git_subcommand(call)
            seen.append(git_subcommand(call))
            shutil.copy(local.paths.marker, saved_marker)

    local = local_workspace(tmp_path, RecordingRunner(check_marker))
    run_once(local)
    assert seen == ["clone", "fetch"]
    # A run killed during the fetch leaves its marker; the next run remakes.
    shutil.copy(saved_marker, local.paths.marker)
    plant_ref(local)
    with locked_worktree(local.workspace, pull_request(local.head)):
        assert not planted_ref_exists(local)


def test_only_clone_and_fetch_get_the_parent_environment(tmp_path: Path) -> None:
    runner = RecordingRunner()
    local = local_workspace(tmp_path, runner)
    run_once(local)
    run_once(local)
    calls = runner.git_calls()
    assert {git_subcommand(call) for call in calls} >= NETWORK | {"worktree"}
    for call in calls:
        settings = call.argv[2 : 2 + 2 * len(HOOK_SETTINGS) : 2]
        assert settings == HOOK_SETTINGS, call.argv
        assert call.env is not None
        if git_subcommand(call) == "clone":
            assert call.env == local.parent_env
        elif git_subcommand(call) == "fetch":
            overlay = clone_repository_env(local.paths.clone)
            assert call.env == {**local.parent_env, **overlay}
        else:
            assert call.env["GIT_CONFIG_GLOBAL"] == os.devnull
            assert call.env["GH_CONFIG_DIR"] == str(local.paths.job.gh_config_dir)


def test_end_of_run_removes_the_state_index(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        worktree.tree_id()
        assert local.paths.job.index.is_file()
    assert not local.paths.job.index.exists()


def test_index_lock_left_by_a_killed_git_does_not_block_the_next_run(
    tmp_path: Path,
) -> None:
    local = local_workspace(tmp_path)
    index_lock = local.paths.job.index.with_name(f"{local.paths.job.index.name}.lock")
    index_lock.parent.mkdir(parents=True, exist_ok=True)
    index_lock.write_text("")
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        worktree.tree_id()
    assert not index_lock.exists()


def test_worktree_never_made_gives_no_head_read(tmp_path: Path) -> None:
    runner = RecordingRunner()
    local = local_workspace(tmp_path, runner)
    with pytest.raises(WorkspaceError, match="run again"):
        run_once(local, head="0" * 40)
    assert not any("HEAD" in call.argv for call in runner.git_calls())
