"""The words before the colon of a pull request's line (slice 103 design, D7)."""

from __future__ import annotations

from enum import StrEnum


class LineLabel(StrEnum):
    """What the watcher does about a pull request. For output only."""

    RUN = "run"
    WOULD_RUN = "would run"
    NO_ROUND = "no round"
    END = "end"
    WOULD_END = "would end"
    WAITING = "waiting"
    LIST = "list"
    WOULD_LIST = "would list"
    SKIPPED = "skipped"
