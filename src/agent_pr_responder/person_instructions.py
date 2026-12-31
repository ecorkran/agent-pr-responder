"""What a person wants of the worker on their pull requests (slice 110, D8)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PersonInstructions:
    """The person's own words, from the settings file on the default branch."""

    login: str
    text: str
