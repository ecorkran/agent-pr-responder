"""Whether a round requests a review (slice 102 design, D9)."""

import pytest

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.round.review_request import (
    COPILOT_REVIEWER,
    ReviewRequestDecision,
    ReviewRequestReason,
    decide_review_request,
    may_request_copilot,
    needs_rules_read,
)
from tests.support.round_setup import repository

LIMIT = 3
REVIEWER = "someone"


def section(**keys: object) -> RepositoryConfig:
    values: dict[str, object] = {
        "round_limit": LIMIT,
        "request_review_from": REVIEWER,
        "request_review": None,
    }
    return repository(**{**values, **keys})


def decide(
    keys: dict[str, object] | None = None,
    *,
    round_number: int = 1,
    pushed: bool = True,
    needs_person: bool = False,
    pushes_bring_review: bool | None = None,
) -> ReviewRequestDecision:
    return decide_review_request(
        section(**(keys or {})),
        round_number,
        pushed,
        needs_person,
        pushes_bring_review,
    )


COPILOT: dict[str, object] = {"request_review_from": COPILOT_REVIEWER}

# One row of D9 each, in its order, with nothing else deciding.
ROWS = [
    (decide({"request_review_from": None}), None, ReviewRequestReason.NO_REVIEWER),
    (decide({"request_review": False}), None, ReviewRequestReason.TURNED_OFF),
    (decide(round_number=LIMIT), None, ReviewRequestReason.LAST_ROUND),
    (decide(needs_person=True), None, ReviewRequestReason.NEEDS_PERSON),
    (decide(pushed=False), None, ReviewRequestReason.NOTHING_PUSHED),
    (decide({"request_review": True}), REVIEWER, ReviewRequestReason.TURNED_ON),
    (
        decide(COPILOT, pushes_bring_review=True),
        None,
        ReviewRequestReason.PUSH_BRINGS_REVIEW,
    ),
    (decide(), REVIEWER, ReviewRequestReason.BY_DEFAULT),
]


@pytest.mark.parametrize(("decision", "reviewer", "reason"), ROWS)
def test_each_row(
    decision: ReviewRequestDecision,
    reviewer: str | None,
    reason: ReviewRequestReason,
) -> None:
    assert decision == ReviewRequestDecision(reviewer, reason)


def test_every_reason_has_a_row() -> None:
    assert {reason for _, _, reason in ROWS} == set(ReviewRequestReason)


def test_copilot_without_the_rule_is_requested() -> None:
    assert decide(COPILOT, pushes_bring_review=False) == ReviewRequestDecision(
        COPILOT_REVIEWER, ReviewRequestReason.BY_DEFAULT
    )


def test_another_reviewer_ignores_the_rules() -> None:
    assert decide(pushes_bring_review=True).reviewer == REVIEWER


def test_turned_on_beats_the_rules() -> None:
    decision = decide({**COPILOT, "request_review": True}, pushes_bring_review=True)
    assert decision.reason is ReviewRequestReason.TURNED_ON


def test_rules_needed_but_not_read_fails() -> None:
    with pytest.raises(ValueError, match="not read"):
        decide(COPILOT)


@pytest.mark.parametrize(
    ("decision", "reason"),
    [
        (
            decide({"request_review_from": None, "request_review": False}),
            ReviewRequestReason.NO_REVIEWER,
        ),
        (
            decide({"request_review": False}, round_number=LIMIT),
            ReviewRequestReason.TURNED_OFF,
        ),
        (
            decide(round_number=LIMIT, needs_person=True),
            ReviewRequestReason.LAST_ROUND,
        ),
        (
            decide(needs_person=True, pushed=False),
            ReviewRequestReason.NEEDS_PERSON,
        ),
        (
            decide({"request_review": True}, pushed=False),
            ReviewRequestReason.NOTHING_PUSHED,
        ),
    ],
)
def test_the_first_row_that_holds_decides(
    decision: ReviewRequestDecision, reason: ReviewRequestReason
) -> None:
    assert decision.reason is reason


def test_rules_are_read_for_copilot_before_the_last_round() -> None:
    assert needs_rules_read(section(**COPILOT), 1)


@pytest.mark.parametrize(
    ("keys", "round_number"),
    [
        (COPILOT, LIMIT),
        ({}, 1),
        ({"request_review_from": None}, 1),
        ({**COPILOT, "request_review": True}, 1),
        ({**COPILOT, "request_review": False}, 1),
    ],
)
def test_rules_are_not_read(keys: dict[str, object], round_number: int) -> None:
    assert not needs_rules_read(section(**keys), round_number)


@pytest.mark.parametrize("keys", [COPILOT, {**COPILOT, "request_review": True}])
def test_copilot_may_be_requested(keys: dict[str, object]) -> None:
    assert may_request_copilot(section(**keys), 1)


@pytest.mark.parametrize(
    ("keys", "round_number"),
    [
        (COPILOT, LIMIT),
        ({}, 1),
        ({"request_review_from": None}, 1),
        ({**COPILOT, "request_review": False}, 1),
    ],
)
def test_copilot_is_never_requested(keys: dict[str, object], round_number: int) -> None:
    assert not may_request_copilot(section(**keys), round_number)
