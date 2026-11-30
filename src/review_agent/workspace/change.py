"""The worktree's change against the pull request's head."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Change:
    """`git diff {head} {tree}` with `--stat`, and in full."""

    stat: str
    diff: str
    tree: str
