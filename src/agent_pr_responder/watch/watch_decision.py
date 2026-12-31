"""Whether the watcher runs a round on a pull request."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WatchDecision:
    """Whether to run, and one line saying why, for a person."""

    run: bool
    explanation: str
    # Whether the round is for a due review, whose findings call the model if it
    # has any. Closing a crashed round never does.
    is_job: bool = False
