"""The data of the open pull requests query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_review.host.github_responses.open_pull_requests_viewer import (
    OpenPullRequestsViewer,
)


class OpenPullRequestsData(BaseModel):
    """`{ viewer }`."""

    viewer: OpenPullRequestsViewer
