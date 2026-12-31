"""Whether the watcher runs a round on a pull request."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WatchDecision:
    """Whether to run, and one line saying why, for a person."""

    run: bool
    explanation: str
    # Whether the round will answer a review, and so call the model. Closing a
    # crashed round does not.
    is_job: bool = False
