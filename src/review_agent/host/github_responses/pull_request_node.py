"""The fields of the pull-request query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.author import Author
from review_agent.host.port import PullRequestState


class PullRequestNode(BaseModel):
    """`{ url title state author headRefName headRefOid }`."""

    url: str
    title: str
    state: PullRequestState
    author: Author | None
    headRefName: str
    headRefOid: str
