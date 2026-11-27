"""Which of a round's commands an outcome belongs to."""

from __future__ import annotations

from enum import StrEnum


class CommandStep(StrEnum):
    """The setup command, the own review, or a check."""

    SETUP = "setup"
    OWN_REVIEW = "own review"
    CHECK = "check"
