"""The pull request of the latest review request query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.id_node import IdNode


class ReviewRequestEvents(BaseModel):
    """`timelineItems(itemTypes: [REVIEW_REQUESTED_EVENT], last: 1) { nodes }`."""

    nodes: list[IdNode]


class ReviewRequestsPullRequest(BaseModel):
    """`pullRequest { timelineItems }`."""

    timelineItems: ReviewRequestEvents
