"""The review a round answers (slice 102 design, D6; slice 108, D4)."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.host.port import SubmittedReview
from agent_pr_responder.logins import login_in
from agent_pr_responder.participants import Participants
from agent_pr_responder.squadron_marker import is_squadron_comment
from agent_pr_responder.target import PullRequestRef


def is_squadron_review(
    review: SubmittedReview, participants: Participants, ref: PullRequestRef
) -> bool:
    """Whether a participant's Squadron run posted `review` on `ref`.

    A reply a participant posts is also a review by that participant, but its
    first comment carries no marker.
    """
    return (
        participants.takes_part(review)
        and review.first_comment_body is not None
        and is_squadron_comment(review.first_comment_body, ref)
    )


def answered_review(
    reviews: Sequence[SubmittedReview],
    reviewers: Sequence[str],
    participants: Participants,
    ref: PullRequestRef,
) -> SubmittedReview | None:
    """The latest candidate review, or None.

    A review by a participant is a candidate only when it is a Squadron review,
    whatever `reviewers` holds. Any other review is one when its author is in
    `reviewers`.
    """
    candidates = [
        review
        for review in reviews
        if (
            is_squadron_review(review, participants, ref)
            if participants.takes_part(review)
            else login_in(review.author_login, reviewers)
        )
    ]
    return max(candidates, key=lambda review: review.submitted_at, default=None)
