"""The pull request of the merge-readiness query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.readiness_commits import ReadinessCommits


class MergeReadinessPullRequest(BaseModel):
    """`pullRequest { headRefOid mergeStateStatus commits }`.

    `mergeStateStatus` is a `str` here and checked against `MergeState` when
    it is mapped, so an unknown value is a `HostError` naming it.
    """

    headRefOid: str
    mergeStateStatus: str
    commits: ReadinessCommits
