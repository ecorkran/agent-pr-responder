"""The result of a command that ran to its end."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CommandResult:
    """Exit code and decoded output of a finished command."""

    returncode: int
    stdout: str
    stderr: str
