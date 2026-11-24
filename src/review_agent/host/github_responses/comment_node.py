"""A top-level pull-request comment."""

from __future__ import annotations

from pydantic import AwareDatetime, BaseModel

from review_agent.host.github_responses.author import Author


class CommentNode(BaseModel):
    """`{ id author { login } body createdAt url }`."""

    id: str
    author: Author | None
    body: str
    createdAt: AwareDatetime
    url: str
