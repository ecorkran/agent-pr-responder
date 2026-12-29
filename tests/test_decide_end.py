"""What the end rule decides: one test per row of D2's table."""

import pytest

from agent_pr_responder.end import EndDecision, EndKind, answered_threads, decide_end
from agent_pr_responder.end.decide_end import (
    DRAFT_REASON,
    NO_CHECK_STATE_REASON,
    PASS_REASON,
)
from agent_pr_responder.host.port import ChecksState, MergeState, ReviewThread
from agent_pr_responder.round_record import Round, Verdict
from tests.support.end_rounds import (
    HEAD_AFTER,
    HEAD_BEFORE,
    OTHER_HEAD,
    THREAD_ID,
    context_of,
    finished_round,
    readiness,
    resolved_thread,
)
from tests.support.round_helpers import open_thread

ANSWERED = {THREAD_ID: Verdict.FIXED}


def decision(
    *,
    checks: ChecksState | None = ChecksState.SUCCESS,
    merge_state: MergeState = MergeState.CLEAN,
    threads: list[ReviewThread] | None = None,
    is_draft: bool = False,
    head: str = HEAD_AFTER,
    readiness_head: str = HEAD_AFTER,
    last: Round | None = None,
) -> EndDecision:
    last = last or finished_round(1, verdicts=ANSWERED)
    context = context_of(last, head=head, is_draft=is_draft)
    ready = readiness(checks, merge_state, readiness_head)
    found = [resolved_thread()] if threads is None else threads
    return decide_end(context, last, found, ready)


def test_a_head_that_differs_from_head_after_is_a_hand_off() -> None:
    result = decision(head=OTHER_HEAD, readiness_head=OTHER_HEAD)
    assert result.kind is EndKind.HAND_OFF
    assert "pushed after" in result.reason


def test_a_head_that_differs_from_head_before_when_nothing_was_pushed() -> None:
    last = finished_round(1, head_after=None)
    result = decision(last=last, head=HEAD_AFTER, readiness_head=HEAD_AFTER)
    assert result.kind is EndKind.HAND_OFF
    assert HEAD_BEFORE in result.reason


def test_a_readiness_for_another_head_is_a_hand_off() -> None:
    result = decision(readiness_head=OTHER_HEAD)
    assert result.kind is EndKind.HAND_OFF
    assert "check state was read for" in result.reason


def test_a_fixed_thread_of_round_1_unresolved_after_round_2_is_counted() -> None:
    rounds = (finished_round(1, verdicts=ANSWERED), finished_round(2))
    context = context_of(*rounds)
    result = decide_end(context, rounds[-1], [open_thread(THREAD_ID)], readiness())
    assert result.kind is EndKind.HAND_OFF
    assert result.reason.startswith("1 thread")


def test_an_unresolved_thread_no_round_answered_does_not_block() -> None:
    result = decision(threads=[open_thread("PRRT_late")])
    assert (result.kind, result.reason) == (EndKind.PASS, PASS_REASON)


def test_a_recorded_thread_the_pull_request_no_longer_has_is_not_counted() -> None:
    assert decision(threads=[]).kind is EndKind.PASS


def test_answered_threads_skips_ids_the_pull_request_lacks() -> None:
    rounds = [
        finished_round(1, verdicts={THREAD_ID: Verdict.FIXED, "GONE": Verdict.REJECTED})
    ]
    found = answered_threads(rounds, [open_thread(THREAD_ID), open_thread("other")])
    assert [thread.id for thread in found] == [THREAD_ID]


def test_a_draft_with_passing_checks_is_a_hand_off() -> None:
    result = decision(is_draft=True)
    assert (result.kind, result.reason) == (EndKind.HAND_OFF, DRAFT_REASON)


def test_the_merge_state_draft_is_the_drafts_hand_off() -> None:
    result = decision(merge_state=MergeState.DRAFT)
    assert (result.kind, result.reason) == (EndKind.HAND_OFF, DRAFT_REASON)


@pytest.mark.parametrize("checks", [ChecksState.PENDING, ChecksState.EXPECTED])
def test_pending_and_expected_checks_wait(checks: ChecksState) -> None:
    result = decision(checks=checks, merge_state=MergeState.UNSTABLE)
    assert result.kind is EndKind.WAIT
    assert checks.value.lower() in result.reason


def test_an_uncomputed_merge_state_with_passing_checks_waits() -> None:
    assert decision(merge_state=MergeState.UNKNOWN).kind is EndKind.WAIT


def test_no_check_state_with_a_clean_merge_state_is_a_hand_off() -> None:
    result = decision(checks=None)
    assert (result.kind, result.reason) == (EndKind.HAND_OFF, NO_CHECK_STATE_REASON)


def test_failed_checks_with_an_unstable_merge_state_name_the_checks() -> None:
    result = decision(checks=ChecksState.FAILURE, merge_state=MergeState.UNSTABLE)
    assert result.kind is EndKind.HAND_OFF
    assert "checks failed" in result.reason


@pytest.mark.parametrize(
    "state", [MergeState.BLOCKED, MergeState.BEHIND, MergeState.DIRTY]
)
def test_a_merge_state_that_is_not_clean_names_the_state(state: MergeState) -> None:
    result = decision(merge_state=state)
    assert result.kind is EndKind.HAND_OFF
    assert state.value in result.reason


def test_has_hooks_and_clean_with_success_pass() -> None:
    for state in (MergeState.HAS_HOOKS, MergeState.CLEAN):
        assert decision(merge_state=state).kind is EndKind.PASS
