"""Whether a round requests a review."""

from __future__ import annotations

from dataclasses import dataclass

from review_agent.round.review_request_reason import ReviewRequestReason


@dataclass(frozen=True)
class ReviewRequestDecision:
    """The reviewer to request, or None, and why."""

    reviewer: str | None
    reason: ReviewRequestReason
