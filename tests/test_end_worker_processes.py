"""end_worker_processes, the child's main, and the calls a run makes with it."""

from __future__ import annotations

import os
import pwd
import signal
import sys
from pathlib import Path

import pytest

import agent_pr_responder.worker_user.end_processes as end_processes
from agent_pr_responder.errors import (
    CommandDirectoryError,
    CommandOutputError,
    CommandStartError,
    CommandTimedOutError,
    WorkspaceError,
)
from agent_pr_responder.process import (
    STDERR_TAIL_CHARACTERS,
    CommandResult,
    OsUser,
    find_os_user,
)
from agent_pr_responder.worker_user.constants import (
    END_PROCESSES_MODULE,
    WORKER_USER_CHILD_TIMEOUT_SECONDS,
)
from agent_pr_responder.worker_user.end_processes import end_worker_processes
from agent_pr_responder.workspace import build_isolated_env
from tests.support.recording_runner import RecordingRunner
from tests.support.replaying_runner import (
    ExpectedCall,
    RecordedCall,
    ReplayingCommandRunner,
)
from tests.support.workspace_setup import (
    local_workspace,
    locked_worktree,
    pull_request,
)

KILL_ARGV = [sys.executable, "-I", "-m", END_PROCESSES_MODULE]
WORKER = OsUser("worker", 10001, 10001, Path("/home/worker"))
OK = CommandResult(0, "", "")


def current_user() -> OsUser:
    user = find_os_user(pwd.getpwuid(os.getuid()).pw_name)
    assert user is not None
    return user


def isolated(tmp_path: Path) -> dict[str, str]:
    return build_isolated_env(
        {"PATH": "/bin", "GH_TOKEN": "secret"}, tmp_path, tmp_path / "git", WORKER
    )


def test_the_child_runs_as_the_worker_with_the_isolated_environment(
    tmp_path: Path,
) -> None:
    env = isolated(tmp_path)
    runner = ReplayingCommandRunner([ExpectedCall(KILL_ARGV, OK)])
    end_worker_processes(runner, WORKER, env)
    (call,) = runner.calls
    assert call.run_as == WORKER
    assert call.timeout == WORKER_USER_CHILD_TIMEOUT_SECONDS
    assert call.env == env
    assert call.env is not None and "GH_TOKEN" not in call.env


def test_a_non_zero_exit_is_a_workspace_error_with_the_end_of_stderr(
    tmp_path: Path,
) -> None:
    stderr = "x" * 5000 + "the end"
    runner = ReplayingCommandRunner(
        [ExpectedCall(KILL_ARGV, CommandResult(3, "", stderr))]
    )
    with pytest.raises(WorkspaceError, match="the end") as caught:
        end_worker_processes(runner, WORKER, isolated(tmp_path))
    assert "exited 3" in str(caught.value)
    tail_length = STDERR_TAIL_CHARACTERS - len("the end")
    assert "x" * tail_length in str(caught.value)
    assert "x" * (tail_length + 1) not in str(caught.value)


@pytest.mark.parametrize(
    "error",
    [
        CommandStartError("no start"),
        CommandTimedOutError("too long"),
        CommandOutputError("not utf-8"),
        CommandDirectoryError("no directory"),
    ],
    ids=["start", "timeout", "output", "directory"],
)
def test_each_runner_error_is_a_workspace_error(
    tmp_path: Path,
    error: CommandStartError
    | CommandTimedOutError
    | CommandOutputError
    | CommandDirectoryError,
) -> None:
    runner = ReplayingCommandRunner([ExpectedCall(KILL_ARGV, error=error)])
    with pytest.raises(WorkspaceError, match=str(error)) as caught:
        end_worker_processes(runner, WORKER, isolated(tmp_path))
    assert caught.value.__cause__ is error


class KillRecorder:
    """Replaces `os.kill` and `os.geteuid` for the child's `main`."""

    def __init__(
        self,
        monkeypatch: pytest.MonkeyPatch,
        euid: int,
        error: OSError | None = None,
    ) -> None:
        self.sent: list[tuple[int, int]] = []
        self._error = error
        monkeypatch.setattr(os, "kill", self._kill)
        monkeypatch.setattr(os, "geteuid", lambda: euid)

    def _kill(self, pid: int, sent: int) -> None:
        self.sent.append((pid, sent))
        if self._error is not None:
            raise self._error


def test_main_sends_sigkill_to_every_process(monkeypatch: pytest.MonkeyPatch) -> None:
    kills = KillRecorder(monkeypatch, euid=10001)
    assert end_processes.main() == 0
    assert kills.sent == [(-1, signal.SIGKILL)]


def test_main_with_no_process_of_the_user_succeeds(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    kills = KillRecorder(monkeypatch, euid=10001, error=ProcessLookupError())
    assert end_processes.main() == 0
    assert kills.sent == [(-1, signal.SIGKILL)]


def test_main_as_root_refuses_and_sends_nothing(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    kills = KillRecorder(monkeypatch, euid=0)
    assert end_processes.main() != 0
    assert kills.sent == []
    assert "root" in capsys.readouterr().err


def test_a_run_ends_the_workers_processes_first_and_before_removal(
    tmp_path: Path,
) -> None:
    seen: list[bool] = []
    paths: list[Path] = []

    def as_user(call: RecordedCall) -> CommandResult:
        seen.append(paths[0].exists())
        return OK

    runner = RecordingRunner(as_user=as_user)
    local = local_workspace(tmp_path, runner, worker_user=current_user())
    paths.append(local.paths.worktree)
    with locked_worktree(local.workspace, pull_request(local.head)):
        pass
    assert runner.calls[0].argv == KILL_ARGV
    assert [call.argv for call in runner.calls].count(KILL_ARGV) == 2
    assert seen == [False, True]
    assert not local.paths.worktree.exists()


def test_the_starts_failing_kill_stops_the_run_before_any_git_call(
    tmp_path: Path,
) -> None:
    runner = RecordingRunner(as_user=lambda call: CommandResult(1, "", "no"))
    local = local_workspace(tmp_path, runner, worker_user=current_user())
    runner.calls.clear()
    with (
        pytest.raises(WorkspaceError, match="exited 1"),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        pytest.fail("the block must not run")
    assert runner.git_calls() == []
    assert not local.paths.marker.exists()


@pytest.mark.parametrize("failure", ["exit", "timeout"])
def test_the_ends_failing_kill_removes_the_worktree_keeps_the_marker_then_raises(
    tmp_path: Path, failure: str
) -> None:
    answers: list[CommandResult] = []

    def as_user(call: RecordedCall) -> CommandResult:
        answers.append(OK)
        if len(answers) == 1:
            return OK
        if failure == "timeout":
            raise CommandTimedOutError("too long")
        return CommandResult(1, "", "no")

    runner = RecordingRunner(as_user=as_user)
    local = local_workspace(tmp_path, runner, worker_user=current_user())
    with (
        pytest.raises(WorkspaceError, match="cannot end the processes|exited 1"),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        pass
    assert not local.paths.worktree.exists()
    assert not local.paths.job.index.exists()
    # A worker that may still run makes the clone's comparison no proof: the
    # next run finds the marker and remakes the clone.
    assert local.paths.marker.exists()
