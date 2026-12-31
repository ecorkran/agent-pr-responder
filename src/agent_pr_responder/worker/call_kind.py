"""What a worker call may do (slice 110 design, D7)."""

from __future__ import annotations

from enum import StrEnum


class WorkerCallKind(StrEnum):
    """It chooses the model's instructions and its tools."""

    # Judge the findings and edit the worktree.
    FIX = "fix"
    # Judge them, with tools that only read.
    LIST = "list"
