"""The data of the authored pull requests query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.authored_pull_request_node import (
    AuthoredPullRequestNode,
)
from review_agent.host.github_responses.search_connection import SearchConnection


class AuthoredPullRequestsData(BaseModel):
    """`{ search }`."""

    search: SearchConnection[AuthoredPullRequestNode]
