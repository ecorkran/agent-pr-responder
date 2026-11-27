"""One failed check as the worker is told about it."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class FailedCheck:
    """The check's arguments and its output."""

    command: Sequence[str]
    output: str
