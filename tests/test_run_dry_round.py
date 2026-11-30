import fcntl
from pathlib import Path

import pytest

from review_agent.errors import RoundRefusedError, SetupFailedError
from review_agent.host.github import PAGE_SIZE, GitHubHost
from review_agent.round import run_dry_round
from review_agent.workspace import Workspace
from review_agent.workspace.workspace_paths import WorkspacePaths, lock_path
from tests.support.dry_round_setup import (
    NUMBER,
    URL,
    RejectingWorker,
    empty_threads,
    host_calls,
    write_config,
)
from tests.support.gh import REF, recorded_calls
from tests.support.git_repos import git_env, make_origin
from tests.support.recording_runner import RecordingRunner, git_subcommand
from tests.support.replaying_runner import ReplayingCommandRunner, failing_runner
from tests.support.workspace_setup import (
    home_env,
    parent_environment,
    write_global_config,
)


def host_over(runner: ReplayingCommandRunner) -> GitHubHost:
    return GitHubHost(runner, PAGE_SIZE)


def local_origin(tmp_path: Path) -> tuple[Path, str]:
    return make_origin(tmp_path, git_env(tmp_path), number=NUMBER)


def workspace_for(
    tmp_path: Path, origin: Path, runner: RecordingRunner | None = None
) -> Workspace:
    return Workspace(
        runner or RecordingRunner(),
        tmp_path / "state",
        lambda ref: str(origin),
        parent_environment(write_global_config(tmp_path)),
    )


def assert_nothing_left(tmp_path: Path) -> None:
    paths = WorkspacePaths(tmp_path / "state", REF)
    assert not paths.worktree.exists()
    assert not paths.marker.exists()
    with lock_path(paths.state_dir).open("a") as handle:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)


def assert_only_the_lock(state_dir: Path) -> None:
    assert [path.name for path in state_dir.iterdir()] == ["lock"]


def test_nothing_to_answer_opens_nothing(tmp_path: Path) -> None:
    host = host_over(ReplayingCommandRunner(host_calls("abc", empty_threads())))
    workspace = Workspace(
        failing_runner(), tmp_path / "state", lambda ref: "", home_env(tmp_path)
    )
    worker = RejectingWorker()
    dry = run_dry_round(URL, write_config(tmp_path), host, workspace, worker)
    assert dry.prepared is None and dry.findings == ()
    assert worker.prompts == []
    assert_only_the_lock(tmp_path / "state")


def test_full_run(tmp_path: Path) -> None:
    origin, head = local_origin(tmp_path)
    host_runner = ReplayingCommandRunner(host_calls(head))
    workspace_runner = RecordingRunner()
    worker = RejectingWorker()
    dry = run_dry_round(
        URL,
        write_config(tmp_path),
        host_over(host_runner),
        workspace_for(tmp_path, origin, workspace_runner),
        worker,
    )
    assert dry.prepared is not None and dry.prepared.failure is None
    assert len(dry.findings) == 2
    assert dry.prepared.answer is not None
    assert len(dry.prepared.answer.findings) == 2
    assert_nothing_left(tmp_path)
    # The read-only guarantee for the host: exactly the reads `findings` makes.
    host_runner.assert_all_called()
    # The read-only guarantee for git: nothing is pushed.
    git_calls = workspace_runner.git_calls()
    assert git_calls
    assert all("push" not in call.argv for call in git_calls)
    assert "push" not in {git_subcommand(call) for call in git_calls}


def test_refusal_before_threads_and_clone(tmp_path: Path) -> None:
    host_runner = ReplayingCommandRunner(recorded_calls())
    workspace = Workspace(
        failing_runner(), tmp_path / "state", lambda ref: "", home_env(tmp_path)
    )
    with pytest.raises(RoundRefusedError, match="merged"):
        run_dry_round(
            URL,
            write_config(tmp_path),
            host_over(host_runner),
            workspace,
            RejectingWorker(),
        )
    assert len(host_runner.calls) == 3
    assert_only_the_lock(tmp_path / "state")


def test_setup_failure_raises_before_the_worker(tmp_path: Path) -> None:
    origin, head = local_origin(tmp_path)
    worker = RejectingWorker()
    with pytest.raises(SetupFailedError, match="false"):
        run_dry_round(
            URL,
            write_config(tmp_path, setup='["false"]'),
            host_over(ReplayingCommandRunner(host_calls(head))),
            workspace_for(tmp_path, origin),
            worker,
        )
    assert worker.prompts == []
    assert_nothing_left(tmp_path)


def test_interrupt_from_the_worker_leaves_nothing(tmp_path: Path) -> None:
    origin, head = local_origin(tmp_path)
    with pytest.raises(KeyboardInterrupt):
        run_dry_round(
            URL,
            write_config(tmp_path),
            host_over(ReplayingCommandRunner(host_calls(head))),
            workspace_for(tmp_path, origin),
            RejectingWorker(interrupt=True),
        )
    assert_nothing_left(tmp_path)
