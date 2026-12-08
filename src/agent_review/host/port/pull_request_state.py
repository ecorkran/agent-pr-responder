"""The states a pull request can be in."""

from __future__ import annotations

from enum import StrEnum


class PullRequestState(StrEnum):
    """A pull request's state as GitHub reports it."""

    OPEN = "OPEN"
    CLOSED = "CLOSED"
    MERGED = "MERGED"
