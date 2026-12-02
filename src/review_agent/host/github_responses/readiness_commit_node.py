"""A pull request's commit node."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.readiness_commit import ReadinessCommit


class ReadinessCommitNode(BaseModel):
    """`commits { nodes { commit } }`: one node of the list."""

    commit: ReadinessCommit
