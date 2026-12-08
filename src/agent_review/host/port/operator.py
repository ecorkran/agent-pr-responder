"""The person agent-review acts for on a host."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Operator:
    """The signed-in login on one host."""

    host: str
    login: str
