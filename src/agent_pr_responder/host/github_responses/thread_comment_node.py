"""A comment inside a review thread."""

from __future__ import annotations

from pydantic import AwareDatetime, BaseModel

from agent_pr_responder.host.github_responses.author import Author


class ThreadCommentNode(BaseModel):
    """`{ author { login } body createdAt url }`."""

    author: Author | None
    body: str
    createdAt: AwareDatetime
    url: str
