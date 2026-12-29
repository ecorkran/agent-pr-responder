"""The refusals that hold for the watcher only (slice 103 D2)."""

from datetime import datetime, timedelta

import pytest

from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.host.port import SubmittedReview
from agent_pr_responder.round import check_unattended_round
from agent_pr_responder.round_record import (
    SCHEMA_VERSION,
    Outcome,
    OutcomeResult,
    Round,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
)
from tests.support.round_helpers import NOW

EARLIER = NOW - timedelta(hours=2)
LATER = NOW + timedelta(hours=2)


def recorded(
    number: int,
    state: RoundState = RoundState.FINISHED,
    review_id: str | None = None,
    submitted_at: datetime | None = None,
) -> Round:
    return Round(
        number=number,
        state=state,
        review_id=review_id,
        review_submitted_at=submitted_at,
        head_before="h",
        started_at=NOW,
    )


def lookup(*rounds: Round) -> RoundRecordLookup:
    record = RoundRecord(schema_version=SCHEMA_VERSION, rounds=list(rounds))
    return RoundRecordLookup(record, None, 0, None)


def review(review_id: str, submitted_at: datetime) -> SubmittedReview:
    return SubmittedReview(review_id, "reviewer", submitted_at)


def test_hand_off_refuses_even_a_newer_review() -> None:
    record = lookup(recorded(1, RoundState.HANDED_TO_PERSON, "PRR_1", NOW))
    with pytest.raises(RoundRefusedError, match="round 1 was handed to a person"):
        check_unattended_round(record, review("PRR_2", LATER))


def test_finished_round_after_a_hand_off_takes_a_newer_review() -> None:
    record = lookup(
        recorded(1, RoundState.HANDED_TO_PERSON, "PRR_1", EARLIER),
        recorded(2, review_id="PRR_2", submitted_at=NOW),
    )
    check_unattended_round(record, review("PRR_3", LATER))


def test_no_review_refuses() -> None:
    record = lookup(recorded(1, review_id="PRR_1", submitted_at=NOW))
    with pytest.raises(RoundRefusedError, match="no review is due.*PRR_1"):
        check_unattended_round(record, None)


def test_no_review_and_no_record_refuses() -> None:
    with pytest.raises(RoundRefusedError) as raised:
        check_unattended_round(RoundRecordLookup(None, None, 0, None), None)
    assert str(raised.value) == "no review is due"


def test_the_review_the_last_round_names_refuses() -> None:
    record = lookup(recorded(1, review_id="PRR_1", submitted_at=NOW))
    with pytest.raises(RoundRefusedError, match="names review PRR_1"):
        check_unattended_round(record, review("PRR_1", NOW))


@pytest.mark.parametrize(
    "rounds",
    [
        (recorded(1, review_id="PRR_2", submitted_at=NOW),),
        (
            recorded(1, review_id="PRR_2", submitted_at=NOW),
            recorded(2),
        ),
    ],
    ids=["named by the last round", "named by an earlier round"],
)
def test_review_older_than_the_latest_named_one_refuses(
    rounds: tuple[Round, ...],
) -> None:
    # A reviewer removed from the configuration makes an older review the answer.
    with pytest.raises(RoundRefusedError, match="no review is due"):
        check_unattended_round(lookup(*rounds), review("PRR_1", EARLIER))


@pytest.mark.parametrize(
    "last",
    [recorded(2), recorded(2, review_id="PRR_0", submitted_at=EARLIER)],
    ids=["names no review", "names an older review"],
)
def test_review_an_earlier_round_names_refuses(last: Round) -> None:
    # A reviewer removed and then added back: the review was answered already.
    record = lookup(recorded(1, review_id="PRR_1", submitted_at=NOW), last)
    with pytest.raises(RoundRefusedError, match="no review is due"):
        check_unattended_round(record, review("PRR_1", NOW))


def test_review_submitted_at_the_same_time_as_the_named_one_is_due() -> None:
    record = lookup(recorded(1, review_id="PRR_1", submitted_at=NOW))
    check_unattended_round(record, review("PRR_2", NOW))


def test_record_with_no_review_named_takes_any_review() -> None:
    check_unattended_round(lookup(recorded(1)), review("PRR_1", EARLIER))


def test_no_record_takes_any_review() -> None:
    record = RoundRecordLookup(None, None, 0, None)
    check_unattended_round(record, review("PRR_1", EARLIER))


def test_an_outcome_refuses_even_a_newer_review() -> None:
    ended = recorded(1, review_id="PRR_1", submitted_at=NOW).model_copy(
        update={
            "outcome": Outcome(
                result=OutcomeResult.READY, head="h", reason=None, decided_at=NOW
            )
        }
    )
    with pytest.raises(RoundRefusedError, match="the pull request ended: ready"):
        check_unattended_round(lookup(ended), review("PRR_2", LATER))
