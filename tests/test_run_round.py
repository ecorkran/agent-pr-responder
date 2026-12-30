import fcntl
from datetime import UTC, datetime, timedelta
from functools import partial
from pathlib import Path

import pytest

from agent_pr_responder.errors import (
    HostError,
    HostWriteError,
    RoundRefusedError,
    SetupFailedError,
    WorkspaceError,
)
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.round import CRASHED_ROUND_REASON, RoundRun, run_round
from agent_pr_responder.round_record import RoundState, Verdict
from agent_pr_responder.settings_source import ConfigSettingsSource
from agent_pr_responder.worker import Worker
from agent_pr_responder.workspace import Workspace
from agent_pr_responder.workspace.workspace_paths import WorkspacePaths, lock_path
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
from tests.support.recording_host import HostMethod
from tests.support.recording_runner import RecordingRunner, git_subcommand
from tests.support.replaying_runner import ReplayingCommandRunner, failing_runner
from tests.support.round_helpers import NOW, branch_head
from tests.support.run_stage import REVIEW_ID, RunStage, recorded_round, run_stage
from tests.support.workspace_setup import (
    OPERATOR_EMAIL,
    home_env,
    parent_environment,
    write_global_config,
)


def host_over(runner: ReplayingCommandRunner) -> GitHubHost:
    return GitHubHost(runner, PAGE_SIZE)


def dry_run(
    config: Path,
    host: GitHubHost,
    workspace: Workspace,
    worker: Worker,
    unattended: bool = False,
) -> RoundRun:
    clock = partial(datetime.now, UTC)
    return run_round(
        URL,
        ConfigSettingsSource(config),
        host,
        workspace,
        worker,
        clock,
        dry_run=True,
        unattended=unattended,
    )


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
        None,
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
        failing_runner(), tmp_path / "state", lambda ref: "", home_env(tmp_path), None
    )
    worker = RejectingWorker()
    dry = dry_run(write_config(tmp_path), host, workspace, worker)
    assert dry.prepared is None and dry.findings == ()
    assert worker.prompts == []
    assert_only_the_lock(tmp_path / "state")


def test_full_run(tmp_path: Path) -> None:
    origin, head = local_origin(tmp_path)
    host_runner = ReplayingCommandRunner(host_calls(head))
    workspace_runner = RecordingRunner()
    worker = RejectingWorker()
    dry = dry_run(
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
    # The read-only guarantee for the host: exactly these reads.
    host_runner.assert_all_called()
    # The read-only guarantee for git: nothing is pushed.
    git_calls = workspace_runner.git_calls()
    assert git_calls
    assert all("push" not in call.argv for call in git_calls)
    assert "push" not in {git_subcommand(call) for call in git_calls}


def test_refusal_before_threads_and_clone(tmp_path: Path) -> None:
    host_runner = ReplayingCommandRunner(recorded_calls())
    workspace = Workspace(
        failing_runner(), tmp_path / "state", lambda ref: "", home_env(tmp_path), None
    )
    with pytest.raises(RoundRefusedError, match="merged"):
        dry_run(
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
        dry_run(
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
        dry_run(
            write_config(tmp_path),
            host_over(ReplayingCommandRunner(host_calls(head))),
            workspace_for(tmp_path, origin),
            RejectingWorker(interrupt=True),
        )
    assert_nothing_left(tmp_path)


def assert_ended_without_a_worktree(stage: RunStage) -> None:
    assert stage.worker.prompts == []
    assert_only_the_lock(stage.local.paths.state_dir)


@pytest.mark.parametrize("author", [None, "someone-else"], ids=["none", "not allowed"])
def test_no_allowed_review_writes_nothing(tmp_path: Path, author: str | None) -> None:
    stage = run_stage(tmp_path)
    if author is not None:
        stage.review(author=author)
    run = stage.run()
    assert run.review is None
    assert run.written is not None and run.written.writes == []
    assert stage.host.writes() == []
    assert_ended_without_a_worktree(stage)


def test_review_the_last_round_names_writes_nothing(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.review()
    stage.seed(recorded_round(1, RoundState.FINISHED, review_id=REVIEW_ID))
    stage.run()
    assert stage.host.writes() == []
    assert_ended_without_a_worktree(stage)


def test_newer_review_is_recorded_as_a_finished_round(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    first = recorded_round(1, RoundState.HANDED_TO_PERSON, review_id=REVIEW_ID)
    stage.seed(first)
    stage.review()
    stage.review("PRR_2")
    stage.run()
    assert stage.host.methods().count(HostMethod.UPDATE_COMMENT) == 1
    assert len(stage.host.comments) == 1
    kept, added = stage.rounds()
    assert kept == first
    assert (added.number, added.state) == (2, RoundState.FINISHED)
    assert added.verdicts == {}
    assert added.review_id == "PRR_2"
    assert added.review_submitted_at == stage.host.reviews[1].submitted_at
    assert (added.head_before, added.started_at) == (stage.local.head, NOW)
    assert_ended_without_a_worktree(stage)


def test_dry_run_with_a_newer_review_writes_nothing(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.review()
    run = stage.run(dry_run=True)
    assert run.written is None and run.review is not None
    assert stage.host.writes() == []
    assert_ended_without_a_worktree(stage)


def test_reviews_read_failing_with_nothing_to_answer(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    error = HostError("cannot read the reviews")
    stage.host.fail(HostMethod.READ_REVIEWS, error)
    with pytest.raises(HostError) as raised:
        stage.run()
    assert raised.value is error
    assert stage.host.writes() == []


CRASHED = recorded_round(
    1, RoundState.STARTED, NOW - timedelta(hours=5), REVIEW_ID
).model_copy(update={"verdicts": {"T1": Verdict.FIXED}, "head_after": "pushed"})


def test_crashed_round_is_closed_and_the_run_ends(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.seed(CRASHED)
    stage.answers(T1="fixed")
    run = stage.run()
    (closed,) = stage.rounds()
    assert closed == CRASHED.model_copy(
        update={
            "state": RoundState.HANDED_TO_PERSON,
            "reason": CRASHED_ROUND_REASON,
        }
    )
    assert run.selection is None and run.failure is None
    methods = stage.host.methods()
    assert HostMethod.READ_REVIEWS not in methods
    assert HostMethod.READ_REVIEW_THREADS not in methods
    assert [call.method for call in stage.host.writes()] == [HostMethod.UPDATE_COMMENT]
    assert_ended_without_a_worktree(stage)


def test_dry_run_leaves_a_crashed_round(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.seed(CRASHED)
    run = stage.run(dry_run=True)
    assert run.selection is None
    assert stage.host.writes() == []


def test_closing_a_crashed_round_failing_is_raised(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.seed(CRASHED)
    stage.host.fail(HostMethod.UPDATE_COMMENT, HostWriteError("refused"))
    with pytest.raises(HostWriteError, match="refused"):
        stage.run()


def test_young_started_round_is_refused(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.seed(recorded_round(1, RoundState.STARTED, NOW - timedelta(hours=1)))
    with pytest.raises(RoundRefusedError, match="older than 14400 seconds"):
        stage.run()
    assert stage.host.writes() == []


def test_unreadable_record_is_refused_in_a_real_run(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.seed()
    stage.host.comments.append(stage.host.comments[0])
    with pytest.raises(RoundRefusedError, match="cannot be read"):
        stage.run()
    assert stage.host.writes() == []


def test_held_lock_raises_before_any_host_call(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    # A second open of the lock file is refused, as another process's would be.
    with (
        stage.local.workspace.run_lock(),
        pytest.raises(WorkspaceError, match="in progress"),
    ):
        stage.run()
    assert stage.host.calls == []


def test_missing_email_raises_before_any_host_call(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.local.global_config.write_text("[user]\n\tname = Someone\n", "utf-8")
    with pytest.raises(WorkspaceError, match="user.email"):
        stage.run()
    assert stage.host.calls == []


def test_dry_run_needs_no_identity(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.local.global_config.write_text("", "utf-8")
    assert stage.run(dry_run=True).failure is None


def test_dry_run_of_a_full_round_writes_nothing(tmp_path: Path) -> None:
    runner = RecordingRunner()
    stage = run_stage(tmp_path, runner, 'request_review_from = "second-reader"\n')
    stage.review()
    stage.answers(T1="fixed", T2="rejected")
    run = stage.run(dry_run=True)
    assert run.prepared is not None and run.prepared.change is not None
    assert run.written is None
    assert stage.host.writes() == []
    subcommands = [git_subcommand(call) for call in runner.git_calls()]
    assert "push" not in subcommands
    assert not [
        call
        for call in runner.git_calls()
        if git_subcommand(call) == "commit-tree"
        and (call.env or {}).get("GIT_AUTHOR_EMAIL") == OPERATOR_EMAIL
    ]
    assert branch_head(stage.local) == stage.local.head
    assert run.review_request is not None
    assert run.review_request.reviewer == "second-reader"
