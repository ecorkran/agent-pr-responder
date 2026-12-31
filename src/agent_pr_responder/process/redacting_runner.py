"""Remove secrets from what commands print (slice 110 design, D5)."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import replace
from pathlib import Path

from agent_pr_responder.errors import ConfigError
from agent_pr_responder.process.command_result import CommandResult
from agent_pr_responder.process.command_runner import CommandRunner
from agent_pr_responder.process.os_user import OsUser

# Replacing something shorter would hit ordinary text and ruin the output.
MINIMUM_SECRET_CHARACTERS = 8
REMOVED_SECRET = "[secret removed]"


class SecretRegister:
    """The values no output may show. It grows as tokens are made."""

    def __init__(self) -> None:
        """Hold nothing yet."""
        self._values: list[str] = []

    def add(self, value: str, source: str) -> None:
        """Hide `value` from now on. `source` names where it is from, for the error.

        Raises:
            ConfigError: the value is too short to be looked for.
        """
        if len(value) < MINIMUM_SECRET_CHARACTERS:
            raise ConfigError(
                f"{source} holds a secret of fewer than {MINIMUM_SECRET_CHARACTERS} "
                "characters, which cannot be kept out of the output"
            )
        if value not in self._values:
            self._values.append(value)
            # The longest first: one can be part of another.
            self._values.sort(key=len, reverse=True)

    def clean(self, text: str) -> str:
        """`text` with every held value replaced."""
        for value in self._values:
            text = text.replace(value, REMOVED_SECRET)
        return text


class RedactingRunner:
    """A command runner whose results hold none of the register's values.

    A secret that a program changed first (encoded, or cut in two) is not
    recognized.
    """

    def __init__(self, runner: CommandRunner, secrets: SecretRegister) -> None:
        """Run through `runner`; what is added to `secrets` later counts too."""
        self._runner = runner
        self._secrets = secrets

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
        """Run `argv`; see `CommandRunner.run`. Its errors hold no output."""
        result = self._runner.run(
            argv,
            timeout=timeout,
            env=env,
            cwd=cwd,
            stdin_text=stdin_text,
            run_as=run_as,
        )
        return replace(
            result,
            stdout=self._secrets.clean(result.stdout),
            stderr=self._secrets.clean(result.stderr),
        )
