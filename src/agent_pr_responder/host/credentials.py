"""The sign-in a call to the host is made with (slice 110 design, D5)."""

from __future__ import annotations

import os
from collections.abc import Mapping
from typing import Protocol


class HostCredentials(Protocol):
    """The sign-in of one repository and purpose, as `gh` and git take it."""

    def environment(self) -> dict[str, str]:
        """The environment of one call to the host.

        Ask for each call and keep nothing: an app's token can be replaced
        between two calls.
        """
        ...


class EnvironmentCredentials:
    """The sign-ins a process environment leads to: one person's own."""

    def __init__(self, environment: Mapping[str, str]) -> None:
        """Hold `environment` itself, so a later change of it is seen."""
        self._environment = environment

    def environment(self) -> dict[str, str]:
        """A copy of the environment as it is now."""
        return dict(self._environment)


PROCESS_CREDENTIALS = EnvironmentCredentials(os.environ)
