"""The `data` of the branch-head query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.branch_head_repository import (
    BranchHeadRepository,
)


class BranchHeadData(BaseModel):
    """`data { repository }`; `repository` is null when not found."""

    repository: BranchHeadRepository | None
