"""What a call that only judges says about a finding (slice 110 design, D7)."""

from __future__ import annotations

from enum import StrEnum


class ListVerdict(StrEnum):
    """Whether a finding is worth fixing."""

    REAL = "real"
    NOT_REAL = "not_real"
    NEEDS_PERSON = "needs_person"
