"""The contract for running a command."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Protocol

from agent_pr_responder.process.command_result import CommandResult
from agent_pr_responder.process.os_user import OsUser


class CommandRunner(Protocol):
    """Runs one command to its end or its timeout."""

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
        run_as: OsUser | None = None,
    ) -> CommandResult:
        """Run `argv` and kill its process group when it ends, however it ends.

        `env`, when given, is the child's whole environment. `cwd`, when given,
        is its working directory. `stdin_text`, when given, is the child's
        stdin as UTF-8; otherwise stdin is empty. `run_as`, when given, starts
        the child as that user, with its group and no supplementary group; the
        caller must be allowed to switch user.

        Raises:
            CommandStartError: the program cannot be started.
            CommandTimedOutError: the timeout passed; the process group was killed.
            CommandOutputError: the output is not UTF-8.
            CommandDirectoryError: `cwd` is not a directory.
        """
        ...
