"""How a pull request is merged."""

from __future__ import annotations

from enum import StrEnum


class MergeMethod(StrEnum):
    """The merge methods `gh pr merge` offers (slice 104 design, D3)."""

    MERGE = "merge"
    SQUASH = "squash"
    REBASE = "rebase"
