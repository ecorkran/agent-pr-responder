"""The repository object of the branch-head query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.ref_node import RefNode


class BranchHeadRepository(BaseModel):
    """`repository { ref }`; `ref` is null when there is no such branch."""

    ref: RefNode | None
