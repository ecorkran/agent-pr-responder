"""Decide whether a round requests a review (slice 102 design, D9)."""

from __future__ import annotations

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.round.review_request_decision import ReviewRequestDecision
from agent_pr_responder.round.review_request_reason import ReviewRequestReason

COPILOT_REVIEWER = "@copilot"


def decide_review_request(
    repository: RepositoryConfig,
    round_number: int,
    pushed: bool,
    needs_person: bool,
    pushes_bring_review: bool | None,
) -> ReviewRequestDecision:
    """Return the decision of the first row of D9 that holds.

    `pushes_bring_review` is None when the branch rules were not read.

    Raises:
        ValueError: the decision depends on the rules and they were not read.
    """
    reviewer = repository.request_review_from
    if reviewer is None:
        return _none(ReviewRequestReason.NO_REVIEWER)
    decided = _decided_before_the_round(repository, round_number)
    if decided is not None:
        return _none(decided)
    if needs_person:
        return _none(ReviewRequestReason.NEEDS_PERSON)
    if not pushed:
        return _none(ReviewRequestReason.NOTHING_PUSHED)
    if repository.request_review:
        return ReviewRequestDecision(reviewer, ReviewRequestReason.TURNED_ON)
    if reviewer == COPILOT_REVIEWER:
        if pushes_bring_review is None:
            raise ValueError("the branch rules decide this request and were not read")
        if pushes_bring_review:
            return _none(ReviewRequestReason.PUSH_BRINGS_REVIEW)
    return ReviewRequestDecision(reviewer, ReviewRequestReason.BY_DEFAULT)


def may_request_copilot(repository: RepositoryConfig, round_number: int) -> bool:
    """Whether the round can end by asking Copilot for a review."""
    return (
        repository.request_review_from == COPILOT_REVIEWER
        and _decided_before_the_round(repository, round_number) is None
    )


def needs_rules_read(repository: RepositoryConfig, round_number: int) -> bool:
    """Whether the decision can depend on the base branch's rules."""
    return repository.request_review is None and may_request_copilot(
        repository, round_number
    )


def _decided_before_the_round(
    repository: RepositoryConfig, round_number: int
) -> ReviewRequestReason | None:
    """Rows 2 and 3, which the configuration and the round number settle."""
    if repository.request_review is False:
        return ReviewRequestReason.TURNED_OFF
    if round_number == repository.round_limit:
        return ReviewRequestReason.LAST_ROUND
    return None


def _none(reason: ReviewRequestReason) -> ReviewRequestDecision:
    return ReviewRequestDecision(None, reason)
