"""The review a round answers (slice 102 design, D6; slice 108, D4)."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.host.port import Operator, SubmittedReview
from agent_pr_responder.logins import login_in
from agent_pr_responder.squadron_marker import is_squadron_comment
from agent_pr_responder.target import PullRequestRef


def is_squadron_review(
    review: SubmittedReview, operator: Operator, ref: PullRequestRef
) -> bool:
    """Whether the operator's Squadron run posted `review` on `ref`.

    A reply the operator or the agent posts is also a review by the operator, but
    its first comment carries no marker.
    """
    return (
        login_in(review.author_login, [operator.login])
        and review.first_comment_body is not None
        and is_squadron_comment(review.first_comment_body, ref)
    )


def answered_review(
    reviews: Sequence[SubmittedReview],
    reviewers: Sequence[str],
    operator: Operator,
    ref: PullRequestRef,
) -> SubmittedReview | None:
    """The latest candidate review, or None.

    A review by the operator is a candidate only when it is a Squadron review,
    whatever `reviewers` holds. Any other review is one when its author is in
    `reviewers`.
    """
    candidates = [
        review
        for review in reviews
        if (
            is_squadron_review(review, operator, ref)
            if login_in(review.author_login, [operator.login])
            else login_in(review.author_login, reviewers)
        )
    ]
    return max(candidates, key=lambda review: review.submitted_at, default=None)
