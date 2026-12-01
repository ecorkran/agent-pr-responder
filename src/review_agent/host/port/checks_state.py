"""The state of a commit's checks, as GitHub rolls them up."""

from __future__ import annotations

from enum import StrEnum


class ChecksState(StrEnum):
    """`StatusCheckRollup.state`."""

    EXPECTED = "EXPECTED"
    ERROR = "ERROR"
    FAILURE = "FAILURE"
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
