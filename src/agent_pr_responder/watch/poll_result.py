"""What one poll came to."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PollResult:
    """Whether anything failed, and the interval the poll's configuration gave.

    `poll_seconds` is None when the configuration did not load.
    """

    failed: bool
    poll_seconds: int | None
