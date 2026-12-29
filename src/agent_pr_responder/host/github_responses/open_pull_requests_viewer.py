"""The viewer of the open pull requests query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.connection import Connection
from agent_pr_responder.host.github_responses.open_pull_request_node import (
    OpenPullRequestNode,
)


class OpenPullRequestsViewer(BaseModel):
    """`viewer { pullRequests }`."""

    pullRequests: Connection[OpenPullRequestNode]
