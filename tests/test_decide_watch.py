"""The watch decision, row by row (slice 103 D2)."""

from dataclasses import replace
from datetime import datetime, timedelta

import pytest

from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.host.port import (
    PullRequest,
    PullRequestComment,
    SubmittedReview,
)
from agent_pr_responder.participants import Participants
from agent_pr_responder.round import answered_review, check_round_can_start
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import (
    SCHEMA_VERSION,
    OutcomeResult,
    Round,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
    find_round_record,
    render_round_record,
)
from agent_pr_responder.squadron_marker import pull_request_key
from agent_pr_responder.watch import WatchDecision, decide_watch
from tests.support.config_text import repository_config
from tests.support.end_rounds import outcome
from tests.support.findings import CREATED_AT
from tests.support.round_helpers import NOW
from tests.support.workspace_setup import REF, pull_request

PARTICIPANTS = Participants("github.com", "operator", "operator")
EARLIER = NOW - timedelta(hours=6)
LATER = NOW + timedelta(hours=1)
NO_RECORD = RoundRecordLookup(None, None, 0, None)
ROUND_LIMIT = 2


def recorded(
    number: int,
    state: RoundState = RoundState.FINISHED,
    review_id: str | None = None,
    submitted_at: datetime | None = None,
    started_at: datetime = EARLIER,
) -> Round:
    return Round(
        number=number,
        state=state,
        review_id=review_id,
        review_submitted_at=submitted_at,
        head_before="h",
        started_at=started_at,
    )


def lookup(*rounds: Round) -> RoundRecordLookup:
    record = RoundRecord(schema_version=SCHEMA_VERSION, rounds=list(rounds))
    return RoundRecordLookup(record, None, 0, None)


def review(
    review_id: str = "PRR_2",
    submitted_at: datetime = LATER,
    author: str | None = "reviewer",
) -> SubmittedReview:
    return SubmittedReview(review_id, author, submitted_at)


def decide(
    round_record: RoundRecordLookup,
    answered: SubmittedReview | None,
    request: PullRequest | None = None,
    round_limit: int = ROUND_LIMIT,
) -> WatchDecision:
    section = repository_config(["reviewer"])
    context = RoundContext(
        ref=REF,
        repository=section.model_copy(update={"round_limit": round_limit}),
        participants=PARTICIPANTS,
        pull_request=request or pull_request("abc123"),
        round_record=round_record,
    )
    return decide_watch(context, answered, NOW)


def test_due_review_runs_and_is_named() -> None:
    decision = decide(NO_RECORD, review())
    assert decision == WatchDecision(
        True,
        "review PRR_2 by reviewer, submitted 2026-11-30T13:00:00Z",
        is_job=True,
    )


def test_due_squadron_review_is_named_as_one() -> None:
    marker = f"<!-- squadron-finding: {pull_request_key(REF)} sha=abc id=1 -->"
    squadron = replace(review(author=PARTICIPANTS.writer), first_comment_body=marker)

    assert decide(NO_RECORD, squadron) == WatchDecision(
        True,
        "Squadron review PRR_2 by operator, submitted 2026-11-30T13:00:00Z",
        is_job=True,
    )


def test_due_review_of_a_deleted_account_runs() -> None:
    decision = decide(NO_RECORD, review(author=None))
    assert decision.run
    assert "by a deleted account" in decision.explanation


def test_no_due_review_gives_no_round() -> None:
    record = lookup(recorded(1, review_id="PRR_2", submitted_at=LATER))
    decision = decide(record, review())
    assert not decision.run
    assert "no review is due" in decision.explanation


def test_old_started_round_runs_to_be_closed() -> None:
    record = lookup(recorded(1, RoundState.STARTED, started_at=EARLIER))
    decision = decide(record, None)
    assert decision == WatchDecision(True, "round 1 will be closed as crashed")


def test_young_started_round_gives_the_refusal() -> None:
    young = NOW - timedelta(hours=1)
    record = lookup(recorded(1, RoundState.STARTED, started_at=young))
    decision = decide(record, review())
    assert not decision.run
    assert "round 1 of " in decision.explanation
    assert "still recorded as started" in decision.explanation


def test_hand_off_gives_no_round_for_a_newer_review() -> None:
    record = lookup(recorded(1, RoundState.HANDED_TO_PERSON, "PRR_1", EARLIER))
    decision = decide(record, review())
    assert decision == WatchDecision(False, "round 1 was handed to a person")


def test_finished_round_after_a_hand_off_runs_for_a_newer_review() -> None:
    first = recorded(1, RoundState.HANDED_TO_PERSON, "PRR_0", EARLIER)
    second = recorded(2, review_id="PRR_1", submitted_at=NOW)
    record = lookup(first, second)
    assert decide(record, review(), round_limit=3).run


def test_round_limit_gives_no_round_and_names_the_limit() -> None:
    record = lookup(
        recorded(1, review_id="PRR_0", submitted_at=EARLIER),
        recorded(2, review_id="PRR_1", submitted_at=NOW),
    )
    decision = decide(record, review())
    assert not decision.run
    assert "the limit is 2" in decision.explanation


def test_no_answered_review_gives_no_round() -> None:
    # Unanswered findings alone do not start a round: the trigger is a review.
    decision = decide(NO_RECORD, None)
    assert decision == WatchDecision(False, "no review is due")


def test_older_review_left_by_a_removed_reviewer_gives_no_round() -> None:
    older = review("PRR_1", EARLIER, "kept")
    newer = review("PRR_2", NOW, "removed")
    answered = answered_review([older, newer], ["kept"], PARTICIPANTS, REF)
    assert answered == older
    record = lookup(recorded(1, review_id="PRR_2", submitted_at=NOW))
    assert not decide(record, answered).run


def test_two_record_comments_give_the_records_error() -> None:
    body = render_round_record(RoundRecord(schema_version=SCHEMA_VERSION, rounds=[]))
    comments = [
        PullRequestComment(f"IC_{n}", PARTICIPANTS.writer, body, CREATED_AT, f"url-{n}")
        for n in (1, 2)
    ]
    record = find_round_record(comments, PARTICIPANTS)
    decision = decide(record, review())
    assert not decision.run
    assert str(record.error) in decision.explanation


@pytest.mark.parametrize("answered", [None, review()], ids=["no review", "review"])
def test_fork_gives_no_round(answered: SubmittedReview | None) -> None:
    fork = replace(pull_request("abc123"), is_cross_repository=True)
    decision = decide(NO_RECORD, answered, fork)
    assert not decision.run
    assert "fork" in decision.explanation


def test_refusal_message_is_the_one_a_round_would_give() -> None:
    request = pull_request("abc123")
    record = lookup(recorded(1), recorded(2))
    section = repository_config(["reviewer"])
    with pytest.raises(RoundRefusedError) as raised:
        check_round_can_start(section, PARTICIPANTS, request, record, NOW)
    assert decide(record, review(), request).explanation == str(raised.value)


def test_a_record_at_the_limit_with_an_outcome_gives_the_limits_line() -> None:
    ended = recorded(2, review_id="PRR_1", submitted_at=NOW).model_copy(
        update={"outcome": outcome(OutcomeResult.READY)}
    )
    record = lookup(recorded(1, review_id="PRR_0", submitted_at=EARLIER), ended)
    decision = decide(record, review())
    assert not decision.run
    assert "the limit is 2" in decision.explanation
