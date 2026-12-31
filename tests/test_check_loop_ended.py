"""When the end rule applies: D1's seven conditions, in order."""

from dataclasses import replace

import pytest

from agent_pr_responder.end import check_loop_ended
from agent_pr_responder.errors import RoundRecordError, RoundRefusedError
from agent_pr_responder.host.port import PullRequestState
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import (
    OutcomeResult,
    Round,
    RoundRecordLookup,
    RoundState,
)
from tests.support.end_rounds import context_of, finished_round, outcome


def check(context: RoundContext) -> Round:
    return check_loop_ended(
        context.repository,
        context.participants,
        context.pull_request,
        context.round_record,
    )


def test_an_unreadable_record_is_refused_naming_the_error() -> None:
    context = context_of()
    lookup = RoundRecordLookup(None, RoundRecordError("bad json"), 0, None)
    context = replace(context, round_record=lookup)
    with pytest.raises(RoundRefusedError, match="cannot be read: bad json"):
        check(context)


def test_below_the_limit_with_a_push_waits_for_a_review() -> None:
    with pytest.raises(RoundRefusedError, match="round 1 waits for a review"):
        check(context_of(finished_round(1)))


def test_below_the_limit_with_no_push_is_returned() -> None:
    last = finished_round(1, head_after=None)
    assert check(context_of(last, head=last.head_before)) == last


def test_more_rounds_than_a_lowered_limit_is_returned() -> None:
    rounds = [finished_round(1), finished_round(2), finished_round(3)]
    assert check(context_of(*rounds, round_limit=2)) == rounds[-1]


def test_exactly_the_limit_with_a_push_is_returned_not_waiting() -> None:
    rounds = [finished_round(1), finished_round(2)]
    assert check(context_of(*rounds, round_limit=2)) == rounds[-1]


@pytest.mark.parametrize("state", [RoundState.STARTED, RoundState.HANDED_TO_PERSON])
def test_a_started_or_handed_last_round_is_refused(state: RoundState) -> None:
    context = context_of(finished_round(1, head_after=None, state=state))
    with pytest.raises(RoundRefusedError, match="round 1"):
        check(context)


def test_an_outcome_ready_is_refused_with_the_ended_message() -> None:
    context = context_of(finished_round(1, result=OutcomeResult.READY))
    with pytest.raises(RoundRefusedError) as raised:
        check(context)
    assert str(raised.value) == "the pull request ended: ready"


def test_an_outcome_merging_is_returned() -> None:
    last = finished_round(1, head_after=None, result=OutcomeResult.MERGING)
    assert check(context_of(last)) == last


def test_an_outcome_merging_on_a_pushed_round_below_a_raised_limit_is_returned() -> (
    None
):
    last = finished_round(1, result=OutcomeResult.MERGING)
    assert check(context_of(last, round_limit=5)) == last


def test_no_record_is_refused() -> None:
    with pytest.raises(RoundRefusedError, match="no round record"):
        check(context_of())


@pytest.mark.parametrize("state", [PullRequestState.CLOSED, PullRequestState.MERGED])
def test_a_closed_or_merged_pull_request_is_refused(state: PullRequestState) -> None:
    context = context_of(finished_round(1, head_after=None))
    closed = replace(context.pull_request, state=state)
    with pytest.raises(RoundRefusedError, match="not open"):
        check(replace(context, pull_request=closed))


def test_a_fork_is_refused() -> None:
    context = context_of(finished_round(1, head_after=None))
    fork = replace(context.pull_request, is_cross_repository=True)
    with pytest.raises(RoundRefusedError, match="fork"):
        check(replace(context, pull_request=fork))


def test_a_merging_marker_on_a_merged_pull_request_is_refused() -> None:
    # The marker is read as `merged` by the measure (D4, D8); `end` has nothing
    # left to decide on a pull request that is no longer open.
    last = finished_round(1).model_copy(
        update={"outcome": outcome(OutcomeResult.MERGING)}
    )
    merged = replace(context_of(last).pull_request, state=PullRequestState.MERGED)
    context = replace(context_of(last), pull_request=merged)
    with pytest.raises(RoundRefusedError, match="merged, not open"):
        check(context)
