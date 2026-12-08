"""How the end rule ended a pull request."""

from __future__ import annotations

from enum import StrEnum


class OutcomeResult(StrEnum):
    """What the end rule decided for a pull request."""

    MERGING = "merging"
    MERGED = "merged"
    READY = "ready"
    HANDED_TO_PERSON = "handed_to_person"
