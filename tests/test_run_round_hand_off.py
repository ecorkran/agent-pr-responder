"""`run_round` for real: failures and hand-offs."""

from collections.abc import Mapping
from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.errors import (
    ChecksFailedError,
    CommandTimedOutError,
    FindingError,
    HostError,
    HostWriteError,
    PushFailedError,
    RoundRefusedError,
    SetupFailedError,
    WorkerError,
    WorkspaceError,
)
from agent_pr_responder.host.github_rules import read_rules_response
from agent_pr_responder.process import CommandResult, CommandRunner, OsUser
from agent_pr_responder.round import CRASHED_ROUND_REASON, RoundRun, WriteKind
from agent_pr_responder.round_record import RoundState, Verdict
from agent_pr_responder.workspace import CloneSnapshot, workspace
from agent_pr_responder.workspace.end_run import end_run
from agent_pr_responder.workspace.workspace_paths import WorkspacePaths
from tests.support.git_repos import commit_file, git
from tests.support.hand_off_stage import (
    AFTER_AGE,
    SECOND_READER,
    handed_off,
    replied,
    stage_with_findings,
)
from tests.support.recording_host import HostMethod
from tests.support.round_helpers import branch_head
from tests.support.run_stage import (
    RunStage,
    recorded_round,
    run_stage,
)
from tests.support.scripted_worker import Step
from tests.support.workspace_setup import PULL_BRANCH


def change_config(stage: RunStage, old: str, new: str) -> None:
    text = stage.config.read_text(encoding="utf-8")
    assert old in text
    stage.config.write_text(text.replace(old, new), encoding="utf-8")


def test_truncated_thread_is_handed_off_without_the_worker(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path)
    stage.host.threads[0] = replace(stage.host.threads[0], comments_truncated=True)
    run = stage.run()
    assert isinstance(run.failure, FindingError)
    assert run.selection is None
    only = handed_off(stage)
    assert only.reason is not None and "more than 100 comments" in only.reason
    assert only.verdicts == {}
    assert stage.worker.prompts == []
    assert run.written is not None
    assert run.written.writes == [WriteKind.HANDED_TO_PERSON]


def test_truncated_thread_in_a_dry_run_is_raised(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path)
    stage.host.threads[0] = replace(stage.host.threads[0], comments_truncated=True)
    with pytest.raises(FindingError):
        stage.run(dry_run=True)
    assert stage.host.writes() == []


def assert_failed_with_reason(
    stage: RunStage, run: RoundRun, error: type[Exception], text: str
) -> str:
    assert isinstance(run.failure, error)
    only = handed_off(stage)
    assert only.reason is not None and text in only.reason
    assert only.head_after is None
    assert replied(stage) == []
    return only.reason


def test_checks_failing_twice(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path)
    change_config(stage, 'checks = [["true"]]', 'checks = [["false"]]')
    stage.worker.steps.append(stage.worker.steps[0])
    run = stage.run()
    assert_failed_with_reason(stage, run, ChecksFailedError, "checks failed twice")
    assert run.prepared is not None and run.prepared.failure is run.failure


def test_worker_with_no_valid_answer_twice(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path)
    stage.worker.steps = [Step("nonsense"), Step("nonsense")]
    run = stage.run()
    assert_failed_with_reason(stage, run, WorkerError, "not valid twice")


def test_failed_clone(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path)
    stage.local.origin.rename(tmp_path / "moved")
    run = stage.run()
    reason = assert_failed_with_reason(stage, run, WorkspaceError, "git clone")
    assert "{state}" in reason
    assert str(stage.local.paths.state_dir) not in reason
    assert stage.worker.prompts == []


def test_failed_setup(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, 'setup = ["false"]\n')
    run = stage.run()
    assert_failed_with_reason(stage, run, SetupFailedError, "setup `false`")
    assert run.prepared is None
    assert stage.worker.prompts == []


def test_moved_branch_is_handed_off(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path)
    local = stage.local
    answered = stage.worker.steps[0]

    def move_the_branch_too(worktree: Path) -> None:
        assert answered.edit is not None
        answered.edit(worktree)
        moved = commit_file(local.origin, "other.txt", "other\n", local.env)
        git(local.origin, "branch", "-f", PULL_BRANCH, moved, env=local.env)

    stage.worker.steps = [Step(answered.message, move_the_branch_too)]
    run = stage.run()
    reason = assert_failed_with_reason(stage, run, PushFailedError, "git push")
    assert run.failure is not None
    assert reason == str(run.failure).splitlines()[0].replace(
        str(local.workspace.state_dir), "{state}"
    ).replace(str(local.workspace.home), "~")
    assert handed_off(stage).verdicts == {"T1": Verdict.FIXED}


def test_second_reply_failing(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, T1="rejected", T2="rejected", T3="rejected")
    stage.host.fail(HostMethod.REPLY_TO_THREAD, HostWriteError("no"), on_call=2)
    run = stage.run()
    assert isinstance(run.failure, HostWriteError)
    only = handed_off(stage)
    assert only.reason == "answering thread T2 failed: no"
    assert set(only.verdicts) == {"T1", "T2", "T3"}
    assert [thread.is_resolved for thread in stage.host.threads] == [
        True,
        False,
        False,
    ]


def test_failed_review_request_keeps_the_pushed_head(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, SECOND_READER)
    stage.host.fail(HostMethod.REQUEST_REVIEW, HostWriteError("no reviewer"))
    run = stage.run()
    only = handed_off(stage)
    assert only.reason == "no reviewer"
    assert only.head_after == branch_head(stage.local)
    assert only.verdicts == {"T1": Verdict.FIXED}
    assert run.written is not None and run.written.review_request is None


def test_head_after_write_failing_still_names_the_head(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path)
    stage.host.fail(HostMethod.UPDATE_COMMENT, HostWriteError("no update"))
    run = stage.run()
    assert isinstance(run.failure, HostWriteError)
    assert handed_off(stage).head_after == branch_head(stage.local)
    assert replied(stage) == []


def test_comment_made_before_the_create_failed(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path)
    error = CommandTimedOutError("gh took too long")
    stage.host.fail(HostMethod.CREATE_COMMENT, error, after=True)
    run = stage.run()
    assert run.failure is error
    assert len(stage.host.comments) == 1
    assert handed_off(stage).verdicts == {}
    assert branch_head(stage.local) == stage.local.head


def test_started_update_applied_before_it_failed(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.seed(recorded_round(1, RoundState.FINISHED))
    stage.review()
    stage.answers(T1="rejected")
    stage.host.fail(HostMethod.UPDATE_COMMENT, HostWriteError("lost"), after=True)
    stage.run()
    assert [(round_.number, round_.state) for round_ in stage.rounds()] == [
        (1, RoundState.FINISHED),
        (2, RoundState.HANDED_TO_PERSON),
    ]
    assert len(stage.host.comments) == 1


def test_hand_off_failing_after_the_started_record(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, T1="rejected")
    first = HostWriteError("no reply")
    second = HostWriteError("no update")
    stage.host.fail(HostMethod.REPLY_TO_THREAD, first)
    stage.host.fail(HostMethod.UPDATE_COMMENT, second)
    run = stage.run()
    assert run.failure is not None and run.failure.__cause__ is first
    assert run.written is not None
    assert run.written.record_error is second
    assert run.written.writes == [WriteKind.ROUND_STARTED]
    (only,) = stage.rounds()
    assert only.state is RoundState.STARTED
    with pytest.raises(RoundRefusedError, match="older than"):
        stage.run()
    stage.run(now=lambda: AFTER_AGE)
    assert stage.rounds()[0].reason == CRASHED_ROUND_REASON


def test_hand_off_failing_before_the_started_record(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, 'setup = ["false"]\n')
    refused = HostWriteError("no comment")
    stage.host.fail(HostMethod.CREATE_COMMENT, refused)
    run = stage.run()
    assert isinstance(run.failure, SetupFailedError)
    assert run.written is not None
    assert run.written.record_error is refused
    assert run.written.writes == []
    assert stage.host.comments == []


def fail_to_remove_the_worktree(monkeypatch: pytest.MonkeyPatch) -> WorkspaceError:
    """Let the run end, then report that removing the worktree failed."""
    error = WorkspaceError("cannot remove the worktree")

    def failing_end_run(
        runner: CommandRunner,
        paths: WorkspacePaths,
        env: Mapping[str, str],
        snapshot: CloneSnapshot | None,
        admin_dir: Path | None,
        worker_user: OsUser | None,
    ) -> list[WorkspaceError]:
        end_run(runner, paths, env, snapshot, admin_dir, worker_user)
        return [error]

    monkeypatch.setattr(workspace, "end_run", failing_end_run)
    return error


def test_worktree_removal_failing_after_finished(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stage = stage_with_findings(tmp_path)
    error = fail_to_remove_the_worktree(monkeypatch)
    run = stage.run()
    assert run.failure is error
    (only,) = stage.rounds()
    assert only.state is RoundState.FINISHED
    assert run.written is not None
    assert run.written.writes[-1] is WriteKind.ROUND_FINISHED


def test_worktree_removal_failing_after_a_hand_off(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stage = stage_with_findings(tmp_path)
    stage.worker.steps = [Step("nonsense"), Step("nonsense")]
    fail_to_remove_the_worktree(monkeypatch)
    run = stage.run()
    assert isinstance(run.failure, WorkerError)
    assert handed_off(stage)
    assert len(stage.host.writes()) == 1


def test_ctrl_c_leaves_the_round_started_for_a_later_run(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, T1="rejected")
    stage.host.fail(HostMethod.REPLY_TO_THREAD, KeyboardInterrupt())
    with pytest.raises(KeyboardInterrupt):
        stage.run()
    assert stage.rounds()[0].state is RoundState.STARTED
    run = stage.run(now=lambda: AFTER_AGE)
    assert run.selection is None
    (closed,) = stage.rounds()
    assert closed.state is RoundState.HANDED_TO_PERSON
    assert closed.reason == CRASHED_ROUND_REASON


def test_rules_read_failing_is_handed_off(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, 'request_review_from = "@copilot"\n')
    with pytest.raises(HostError) as raised:
        read_rules_response(CommandResult(1, "", "gh: Not Found (HTTP 404)"))
    stage.host.fail(HostMethod.PUSHES_BRING_REVIEW, raised.value)
    run = stage.run()
    assert run.failure is raised.value
    reason = handed_off(stage).reason
    assert reason is not None and "request_review" in reason
    assert stage.worker.prompts == []
