"""One pull request of an author's listing."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.port import PullRequestState


class AuthoredPullRequestNode(BaseModel):
    """`... on PullRequest { url state }`."""

    url: str
    state: PullRequestState
