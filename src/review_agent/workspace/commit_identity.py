"""Who a pushed commit is by."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CommitIdentity:
    """The author and committer of a commit."""

    name: str
    email: str
