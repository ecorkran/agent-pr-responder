"""The verdicts on a finding."""

from __future__ import annotations

from enum import StrEnum


class Verdict(StrEnum):
    """What a round decided about one finding."""

    FIXED = "fixed"
    REJECTED = "rejected"
    NEEDS_PERSON = "needs_person"
