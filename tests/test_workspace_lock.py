import fcntl
import subprocess
import sys
from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import CommandResult, SubprocessCommandRunner
from agent_pr_responder.workspace import RunLock, Workspace, build_git_args
from agent_pr_responder.workspace.workspace_paths import jobs_dir, lock_path
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner
from tests.support.root_marker import skip_as_root
from tests.support.workspace_setup import (
    LocalWorkspace,
    home_env,
    local_workspace,
    locked_worktree,
    pull_request,
)

HOLD_LOCK = (
    "import fcntl, sys, time\n"
    "handle = open(sys.argv[1], 'a')\n"
    "fcntl.flock(handle.fileno(), fcntl.LOCK_EX)\n"
    "print('held', flush=True)\n"
    "time.sleep(60)\n"
)


def lock_is_free(path: Path) -> bool:
    with path.open("a") as handle:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            # Another holder has it: the answer is "not free".
            return False
        return True


def test_first_run_creates_state_directory_with_parents(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    state = tmp_path / "deep" / "er" / "state"
    workspace = Workspace(
        SubprocessCommandRunner(),
        state,
        lambda ref: str(local.origin),
        local.parent_env,
        None,
    )
    assert not state.exists()
    with workspace.run_lock() as lock:
        assert lock.path.is_file()
        assert lock.path.parent == state
        with workspace.open_worktree(pull_request(local.head), lock) as worktree:
            assert worktree.path.is_dir()


def test_lock_held_by_another_process(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    local.paths.state_dir.mkdir(parents=True)
    holder = subprocess.Popen(
        [sys.executable, "-c", HOLD_LOCK, str(lock_path(local.paths.state_dir))],
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        assert holder.stdout is not None and holder.stdout.readline() == "held\n"
        with (
            pytest.raises(WorkspaceError, match="a run is in progress"),
            local.workspace.run_lock(),
        ):
            pytest.fail("the block must not run")
        assert sorted(p.name for p in local.paths.state_dir.iterdir()) == ["lock"]
    finally:
        holder.kill()
        holder.wait()


def test_lock_released_after_block(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with local.workspace.run_lock() as lock:
        assert lock.path == lock_path(local.paths.state_dir)
        assert not lock_is_free(lock.path)
    assert lock_is_free(lock_path(local.paths.state_dir))


def test_lock_released_after_exception(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with pytest.raises(RuntimeError), local.workspace.run_lock():
        raise RuntimeError("block failed")
    assert lock_is_free(lock_path(local.paths.state_dir))


def assert_lock_refused(local: LocalWorkspace, lock: RunLock) -> None:
    """`open_worktree` raises for `lock` before it touches anything."""
    with (
        pytest.raises(WorkspaceError, match="not the one this workspace holds"),
        local.workspace.open_worktree(pull_request(local.head), lock),
    ):
        pytest.fail("the block must not run")
    assert not local.paths.job.gh_config_dir.exists()


def test_open_worktree_refuses_another_workspaces_lock(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    other = Workspace(
        SubprocessCommandRunner(),
        tmp_path / "other",
        lambda ref: str(local.origin),
        local.parent_env,
        None,
    )
    with local.workspace.run_lock(), other.run_lock() as lock:
        assert_lock_refused(local, lock)


def test_open_worktree_refuses_a_released_lock(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with local.workspace.run_lock() as lock:
        pass
    assert_lock_refused(local, lock)


def test_open_worktree_refuses_a_hand_built_lock(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with local.workspace.run_lock() as lock:
        assert_lock_refused(local, RunLock(lock.path))


def test_isolation_gh_is_emptied(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    leftover = local.paths.job.gh_config_dir / "hosts.yml"
    leftover.parent.mkdir(parents=True)
    leftover.write_text("oauth_token: secret\n")
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert not leftover.exists()
        assert worktree.env["GH_CONFIG_DIR"] == str(local.paths.job.gh_config_dir)


@pytest.mark.parametrize(
    ("output", "message"),
    [("git version 2.31.9\n", "too old"), ("not git at all\n", "cannot read")],
)
def test_old_or_unreadable_git_version(
    tmp_path: Path, output: str, message: str
) -> None:
    runner = ReplayingCommandRunner(
        [ExpectedCall(build_git_args(["--version"]), CommandResult(0, output, ""))]
    )
    workspace = Workspace(
        runner, tmp_path / "state", lambda ref: "", home_env(tmp_path), None
    )
    with (
        pytest.raises(WorkspaceError, match=message),
        locked_worktree(workspace, pull_request("abc")),
    ):
        pytest.fail("the block must not run")
    runner.assert_all_called()
    assert not jobs_dir(tmp_path / "state").exists()


@skip_as_root
def test_unwritable_state_directory(tmp_path: Path) -> None:
    parent = tmp_path / "read-only"
    parent.mkdir()
    parent.chmod(0o500)
    state = parent / "state"
    workspace = Workspace(
        SubprocessCommandRunner(), state, lambda ref: "", home_env(tmp_path), None
    )
    try:
        with (
            pytest.raises(WorkspaceError, match=str(state)),
            workspace.run_lock(),
        ):
            pytest.fail("the block must not run")
    finally:
        parent.chmod(0o700)
