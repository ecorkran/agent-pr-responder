"""GitHub's merge states of a pull request."""

from __future__ import annotations

from enum import StrEnum


class MergeState(StrEnum):
    """`PullRequest.mergeStateStatus`: all eight values GitHub has.

    `DRAFT` is deprecated in favour of `isDraft` but is still read, so a
    draft's read cannot fail on it (slice 104 design, D2).
    """

    BEHIND = "BEHIND"
    BLOCKED = "BLOCKED"
    CLEAN = "CLEAN"
    DIRTY = "DIRTY"
    DRAFT = "DRAFT"
    HAS_HOOKS = "HAS_HOOKS"
    UNKNOWN = "UNKNOWN"
    UNSTABLE = "UNSTABLE"
