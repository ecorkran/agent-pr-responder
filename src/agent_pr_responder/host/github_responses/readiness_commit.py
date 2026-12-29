"""The head commit of the merge-readiness query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.status_check_rollup import (
    StatusCheckRollup,
)


class ReadinessCommit(BaseModel):
    """`commit { oid statusCheckRollup }`; the rollup is null with no check."""

    oid: str
    statusCheckRollup: StatusCheckRollup | None
