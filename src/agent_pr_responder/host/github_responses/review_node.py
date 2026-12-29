"""A pull-request review."""

from __future__ import annotations

from pydantic import AwareDatetime, BaseModel

from agent_pr_responder.host.github_responses.author import Author
from agent_pr_responder.host.github_responses.review_comments import ReviewComments


class ReviewNode(BaseModel):
    """A review; a pending one has no time.

    `comments` holds at most the first comment. It is required: read as absent,
    it would hide every Squadron review.
    """

    id: str
    author: Author | None
    submittedAt: AwareDatetime | None
    comments: ReviewComments
