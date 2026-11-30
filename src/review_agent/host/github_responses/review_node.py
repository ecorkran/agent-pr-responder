"""A pull-request review."""

from __future__ import annotations

from pydantic import AwareDatetime, BaseModel

from review_agent.host.github_responses.author import Author


class ReviewNode(BaseModel):
    """`{ id author { login } submittedAt }`; a pending review has no time."""

    id: str
    author: Author | None
    submittedAt: AwareDatetime | None
