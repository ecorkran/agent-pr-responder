"""The contract for running a command."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Protocol

from review_agent.process.command_result import CommandResult


class CommandRunner(Protocol):
    """Runs one command to its end or its timeout."""

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
    ) -> CommandResult:
        """Run `argv`; `env`, when given, is the child's whole environment.

        Raises:
            CommandStartError: the program cannot be started.
            CommandTimedOutError: the timeout passed; the process group was killed.
            CommandOutputError: the output is not UTF-8.
        """
        ...
