"""The review a round answers (slice 102 design, D6)."""

from __future__ import annotations

from collections.abc import Sequence

from review_agent.host.port import SubmittedReview
from review_agent.logins import login_in


def answered_review(
    reviews: Sequence[SubmittedReview], reviewers: Sequence[str]
) -> SubmittedReview | None:
    """The latest review submitted by an allowed reviewer, or None."""
    allowed = [review for review in reviews if login_in(review.author_login, reviewers)]
    return max(allowed, key=lambda review: review.submitted_at, default=None)
