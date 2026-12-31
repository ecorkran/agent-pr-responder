"""A workspace with a worker user: the git file, the hand-over and `run_as`.

The worker user here is the current user, so `give_tree` works without root and
no test switches user.
"""

from __future__ import annotations

import os
import pwd
from pathlib import Path

import pytest

import agent_pr_responder.workspace.workspace as workspace_module
from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.host.credentials import EnvironmentCredentials
from agent_pr_responder.process import CommandResult, OsUser, find_os_user
from agent_pr_responder.workspace import Worktree
from tests.support.git_repos import git
from tests.support.recording_runner import RecordingRunner
from tests.support.replaying_runner import (
    ExpectedCall,
    RecordedCall,
    ReplayingCommandRunner,
)
from tests.support.workspace_setup import (
    REF,
    LocalWorkspace,
    local_workspace,
    locked_worktree,
    pull_request,
)


def killed(call: RecordedCall) -> CommandResult:
    """The answer to the kill child, which these tests never run."""
    return CommandResult(0, "", "")


def current_user() -> OsUser:
    user = find_os_user(pwd.getpwuid(os.getuid()).pw_name)
    assert user is not None
    return user


def safe_directories(config_file: Path, env: dict[str, str]) -> list[str]:
    output = git(
        config_file.parent,
        "config",
        "--file",
        str(config_file),
        "--get-all",
        "safe.directory",
        env=env,
    )
    return output.splitlines()


def test_no_git_call_runs_as_the_worker_user(tmp_path: Path) -> None:
    runner = RecordingRunner(as_user=killed)
    local = local_workspace(tmp_path, runner, worker_user=current_user())
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        (worktree.path / "new.txt").write_text("new\n", "utf-8")
        tree = worktree.tree_id()
        assert worktree.changed()
        worktree.read_change(tree)
        worktree.clone_snapshot()
    assert runner.git_calls()
    assert all(call.run_as is None for call in runner.git_calls())


def test_the_git_file_holds_the_worktree_and_the_environment_names_it(
    tmp_path: Path,
) -> None:
    local = local_workspace(
        tmp_path, RecordingRunner(as_user=killed), worker_user=current_user()
    )
    config_file = local.paths.job.git_config
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert worktree.env["GIT_CONFIG_GLOBAL"] == str(config_file)
        assert safe_directories(config_file, local.env) == [str(worktree.path)]


def test_a_file_left_by_an_earlier_run_is_replaced(tmp_path: Path) -> None:
    local = local_workspace(
        tmp_path, RecordingRunner(as_user=killed), worker_user=current_user()
    )
    config_file = local.paths.job.git_config
    config_file.parent.mkdir(parents=True)
    git(
        config_file.parent,
        "config",
        "--file",
        str(config_file),
        "safe.directory",
        "/another/worktree",
        env=local.env,
    )
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert safe_directories(config_file, local.env) == [str(worktree.path)]


def test_a_path_that_needs_quoting_is_read_back_exactly(tmp_path: Path) -> None:
    awkward = tmp_path / 'a b"c\\d#e'
    awkward.mkdir()
    local = local_workspace(
        awkward, RecordingRunner(as_user=killed), worker_user=current_user()
    )
    config_file = local.paths.job.git_config
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert safe_directories(config_file, local.env) == [str(worktree.path)]
        assert "#e" in str(worktree.path)


def test_a_failing_hand_over_removes_what_the_run_made(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    local = local_workspace(
        tmp_path, RecordingRunner(as_user=killed), worker_user=current_user()
    )

    def refuse(root: Path, user: OsUser) -> None:
        raise WorkspaceError(f"cannot give {root} to {user.name}")

    monkeypatch.setattr(workspace_module, "give_tree", refuse)
    with (
        pytest.raises(WorkspaceError, match="cannot give"),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        pytest.fail("the block must not run")
    assert not local.paths.worktree.exists()
    assert not local.paths.job.index.exists()
    assert not local.paths.marker.exists()


def test_without_a_worker_user_nothing_is_written(local_plain: LocalWorkspace) -> None:
    config_file = local_plain.paths.job.git_config
    with locked_worktree(local_plain.workspace, pull_request(local_plain.head)) as tree:
        assert tree.env["GIT_CONFIG_GLOBAL"] == os.devnull
    assert not config_file.exists()


def test_each_shared_job_finds_an_empty_home(tmp_path: Path) -> None:
    runner = RecordingRunner(as_user=killed)
    local = local_workspace(
        tmp_path, runner, worker_user=current_user(), home_per_job=True
    )
    home = local.paths.job.home
    for _ in range(2):
        with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
            assert worktree.env["HOME"] == str(home)
            assert worktree.env["TMPDIR"] == str(home / "tmp")
            assert [path.name for path in home.rglob("*")] == ["tmp"]
            assert home.stat().st_mode & 0o777 == 0o700
            (home / ".profile").write_text("left\n", encoding="utf-8")
            (home / "tmp" / "left").write_text("left\n", encoding="utf-8")
        assert not home.exists()


def test_a_shared_job_opens_its_own_clone_and_closes_the_others(
    tmp_path: Path,
) -> None:
    runner = RecordingRunner(as_user=killed)
    local = local_workspace(
        tmp_path, runner, worker_user=current_user(), home_per_job=True
    )
    others = [
        local.paths.clones_dir / "other.git",
        local.paths.clones_dir.parent / "someone" / "else.git",
    ]
    for other in others:
        other.mkdir(parents=True)
        other.chmod(0o755)

    def modes(*clones: Path) -> set[int]:
        return {clone.stat().st_mode & 0o777 for clone in clones}

    with locked_worktree(local.workspace, pull_request(local.head)):
        assert modes(local.paths.clone) == {0o755}
        assert modes(*others) == {0o700}

    local.workspace.clear_jobs()
    assert modes(local.paths.clone, *others) == {0o700}


def test_what_a_killed_job_left_is_gone_before_the_next(tmp_path: Path) -> None:
    local = local_workspace(
        tmp_path,
        RecordingRunner(as_user=killed),
        worker_user=current_user(),
        home_per_job=True,
    )
    left = local.paths.job.home / ".profile"
    left.parent.mkdir(parents=True)
    left.write_text("left\n", encoding="utf-8")
    with locked_worktree(local.workspace, pull_request(local.head)):
        assert not left.exists()


def test_a_home_that_cannot_be_removed_stops_the_job(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    local = local_workspace(
        tmp_path,
        RecordingRunner(as_user=killed),
        worker_user=current_user(),
        home_per_job=True,
    )

    def refuse(path: Path) -> None:
        raise WorkspaceError(f"cannot remove {path}")

    monkeypatch.setattr(workspace_module, "remove_tree", refuse)
    with (
        pytest.raises(WorkspaceError, match=f"cannot remove .*/{REF.number}$"),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        pytest.fail("the block must not run")


def test_a_home_for_each_job_needs_a_worker_user(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="needs a worker user"):
        local_workspace(tmp_path, home_per_job=True)


@pytest.fixture
def local_plain(tmp_path: Path) -> LocalWorkspace:
    return local_workspace(tmp_path)


def worktree_with(runner: ReplayingCommandRunner, user: OsUser | None) -> Worktree:
    return Worktree(
        Path("/wt"),
        "abc",
        Path("/clone"),
        Path("/clone/worktrees/wt"),
        Path("/index"),
        runner,
        {"PATH": "/bin"},
        credentials=EnvironmentCredentials({}),
        run_as=user,
    )


@pytest.mark.parametrize("user", [None, current_user()], ids=["none", "worker"])
def test_worktree_run_passes_its_user_to_the_runner(user: OsUser | None) -> None:
    runner = ReplayingCommandRunner([ExpectedCall(["id"], CommandResult(0, "", ""))])
    worktree_with(runner, user).run(["id"], timeout=1)
    assert runner.calls[0].run_as == user
