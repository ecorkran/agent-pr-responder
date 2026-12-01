"""The commits of the merge-readiness query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.readiness_commit_node import (
    ReadinessCommitNode,
)


class ReadinessCommits(BaseModel):
    """`commits(last: 1) { nodes }`; it has no page info."""

    nodes: list[ReadinessCommitNode]
