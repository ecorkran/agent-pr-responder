"""`end_pull_request` on every path of the Data Flow, over the recording host."""

from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.end import (
    MERGE_ACCEPTED_REASON,
    EndKind,
    merge_not_confirmed_reason,
)
from agent_pr_responder.errors import (
    CommandTimedOutError,
    HostError,
    HostWriteError,
    RoundRefusedError,
    WorkspaceError,
)
from agent_pr_responder.host.port import (
    ChecksState,
    MergeMethod,
    MergeReadiness,
    MergeState,
    PullRequestState,
)
from agent_pr_responder.round_record import OutcomeResult
from agent_pr_responder.target import PullRequestRef
from tests.support.end_rounds import HEAD_AFTER
from tests.support.end_stage import EndStage, end_stage
from tests.support.recording_host import HostMethod
from tests.support.round_helpers import rounds_written

ENDED = "the pull request ended"


def test_pass_without_merge_method_records_ready_in_one_write(tmp_path: Path) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    run = stage.end()
    assert run.decision.kind is EndKind.PASS
    assert run.outcome is not None and run.outcome.result is OutcomeResult.READY
    assert run.outcome.head == stage.head
    assert len(stage.host.writes()) == 1
    assert stage.outcomes() == [OutcomeResult.READY]
    assert stage.merge_calls() == []


def test_a_push_after_the_readiness_read_is_a_hand_off_not_ready(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    host = stage.host
    pushed_head = "f" * 40
    read_readiness = host.read_merge_readiness

    def push_after_the_read(ref: PullRequestRef) -> MergeReadiness:
        readiness = read_readiness(ref)
        host.pull_request = replace(host.pull_request, head_sha=pushed_head)
        return readiness

    monkeypatch.setattr(host, "read_merge_readiness", push_after_the_read)
    run = stage.end()
    assert run.outcome is not None
    assert run.outcome.result is OutcomeResult.HANDED_TO_PERSON
    assert run.outcome.reason is not None
    assert "someone pushed after the last round" in run.outcome.reason
    assert stage.outcomes() == [OutcomeResult.HANDED_TO_PERSON]


def test_pass_with_merge_method_writes_merging_then_merged(tmp_path: Path) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.end()
    written = [r.outcome.result for r in rounds_written(stage.host) if r.outcome]
    assert written == [OutcomeResult.MERGING, OutcomeResult.MERGED]
    assert stage.merge_calls() == [(MergeMethod.SQUASH, stage.head)]


def test_wait_writes_nothing(tmp_path: Path) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    stage.readiness(ChecksState.PENDING, MergeState.UNSTABLE)
    run = stage.end()
    assert run.decision.kind is EndKind.WAIT
    assert run.outcome is None
    assert stage.host.writes() == []


def test_hand_off_writes_the_reason(tmp_path: Path) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    stage.readiness(ChecksState.FAILURE, MergeState.UNSTABLE)
    run = stage.end()
    assert run.outcome is not None
    assert run.outcome.result is OutcomeResult.HANDED_TO_PERSON
    assert run.outcome.reason == run.decision.reason
    assert stage.outcomes() == [OutcomeResult.HANDED_TO_PERSON]


def test_a_null_rollup_with_merge_method_is_a_hand_off_with_no_merge(
    tmp_path: Path,
) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.readiness(None)
    run = stage.end()
    assert run.decision.kind is EndKind.HAND_OFF
    assert stage.merge_calls() == []


def second_run_is_refused(stage: EndStage, result: OutcomeResult) -> None:
    writes = len(stage.host.writes())
    with pytest.raises(RoundRefusedError, match=f"{ENDED}: {result}"):
        stage.end()
    assert len(stage.host.writes()) == writes
    assert len(stage.merge_calls()) == 1


def test_a_merge_that_exits_non_zero_is_a_hand_off_with_no_second_merge(
    tmp_path: Path,
) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.host.fail(HostMethod.MERGE, HostWriteError("head branch was modified\nmore"))
    run = stage.end()
    assert run.outcome is not None
    assert run.outcome.result is OutcomeResult.HANDED_TO_PERSON
    assert run.outcome.reason == "head branch was modified"
    second_run_is_refused(stage, OutcomeResult.HANDED_TO_PERSON)


def test_a_merge_timeout_after_it_applied_reads_merged(tmp_path: Path) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.host.fail(HostMethod.MERGE, CommandTimedOutError("slow"), after=True)
    stage.end()
    assert stage.outcomes() == [OutcomeResult.MERGED]


def test_a_merge_timeout_before_it_applied_is_a_hand_off(tmp_path: Path) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.host.fail(HostMethod.MERGE, CommandTimedOutError("slow"))
    run = stage.end()
    assert run.outcome is not None and run.outcome.reason == "slow"
    second_run_is_refused(stage, OutcomeResult.HANDED_TO_PERSON)


def test_a_merge_accepted_but_not_done_is_a_hand_off(tmp_path: Path) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.host.merge_applies = False
    run = stage.end()
    assert run.outcome is not None
    assert run.outcome.reason == MERGE_ACCEPTED_REASON


def test_a_failed_write_of_merged_raises_and_the_record_holds_merging(
    tmp_path: Path,
) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.host.fail(HostMethod.UPDATE_COMMENT, HostWriteError("lost"), on_call=2)
    with pytest.raises(HostWriteError, match="lost"):
        stage.end()
    assert stage.outcomes() == [OutcomeResult.MERGING]
    assert stage.host.pull_request.state is PullRequestState.MERGED


def test_a_failed_read_after_the_merge_raises_with_merging_recorded(
    tmp_path: Path,
) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.host.fail(HostMethod.READ_PULL_REQUEST, HostError("down"), on_call=2)
    with pytest.raises(HostError, match="down"):
        stage.end()
    assert stage.outcomes() == [OutcomeResult.MERGING]


@pytest.mark.parametrize("dry_run", [False, True])
def test_merging_on_an_open_pull_request_is_a_hand_off_with_no_reads(
    tmp_path: Path, dry_run: bool
) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over(OutcomeResult.MERGING)
    stage.host.readiness = None  # a readiness read would fail the test
    run = stage.end(dry_run=dry_run)
    reason = merge_not_confirmed_reason(HEAD_AFTER)
    assert run.decision.reason == reason
    assert run.threads is None and run.readiness is None
    methods = stage.host.methods()
    assert HostMethod.READ_MERGE_READINESS not in methods
    assert HostMethod.READ_REVIEW_THREADS not in methods
    assert stage.merge_calls() == []
    if dry_run:
        assert stage.host.writes() == []
    else:
        assert run.outcome is not None and run.outcome.reason == reason
        assert stage.outcomes() == [OutcomeResult.HANDED_TO_PERSON]


def test_a_failed_readiness_read_raises_with_nothing_written(tmp_path: Path) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    stage.host.fail(HostMethod.READ_MERGE_READINESS, HostError("down"))
    with pytest.raises(HostError, match="down"):
        stage.end()
    assert stage.host.writes() == []
    assert stage.end().outcome is not None


def test_no_round_record_is_refused_with_no_reads_of_threads_or_readiness(
    tmp_path: Path,
) -> None:
    stage = end_stage(tmp_path)
    with pytest.raises(RoundRefusedError, match="no round record"):
        stage.end()
    assert HostMethod.READ_REVIEW_THREADS not in stage.host.methods()
    assert HostMethod.READ_MERGE_READINESS not in stage.host.methods()


@pytest.mark.parametrize(
    ("merge", "checks", "merge_state"),
    [
        (False, ChecksState.SUCCESS, MergeState.CLEAN),
        (True, ChecksState.SUCCESS, MergeState.CLEAN),
        (False, ChecksState.PENDING, MergeState.UNSTABLE),
        (False, ChecksState.FAILURE, MergeState.UNSTABLE),
    ],
    ids=["pass", "pass-with-merge", "wait", "hand-off"],
)
def test_a_dry_run_writes_and_merges_nothing(
    tmp_path: Path, merge: bool, checks: ChecksState, merge_state: MergeState
) -> None:
    stage = end_stage(tmp_path, merge=merge)
    stage.seed_over()
    stage.readiness(checks, merge_state)
    run = stage.end(dry_run=True)
    assert run.outcome is None and run.dry_run
    assert stage.host.writes() == []
    assert stage.merge_calls() == []


def test_a_lock_held_by_another_run_fails_with_no_host_call(tmp_path: Path) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    with (
        stage.stage.local.workspace.run_lock(),
        pytest.raises(WorkspaceError, match="in progress"),
    ):
        stage.end()
    assert stage.host.calls == []
