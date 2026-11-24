"""The states of a round."""

from __future__ import annotations

from enum import StrEnum


class RoundState(StrEnum):
    """Where a round stands."""

    STARTED = "started"
    FINISHED = "finished"
    HANDED_TO_PERSON = "handed_to_person"
