"""The fields of the pull-request query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.author import Author
from agent_pr_responder.host.github_responses.head_repository_node import (
    HeadRepositoryNode,
)
from agent_pr_responder.host.port import PullRequestState


class PullRequestNode(BaseModel):
    """The pull-request node's fields, as `PULL_REQUEST_QUERY` names them."""

    id: str
    url: str
    title: str
    state: PullRequestState
    author: Author | None
    baseRefName: str
    headRefName: str
    headRefOid: str
    isDraft: bool
    isCrossRepository: bool
    headRepository: HeadRepositoryNode | None
