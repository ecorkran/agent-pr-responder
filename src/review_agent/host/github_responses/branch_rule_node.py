"""One rule of the branch-rules response."""

from __future__ import annotations

from pydantic import BaseModel


class BranchRuleNode(BaseModel):
    """`{ type parameters }`; many rule types have no parameters."""

    type: str
    parameters: dict[str, object] | None = None
