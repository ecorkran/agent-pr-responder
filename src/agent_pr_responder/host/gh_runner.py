"""The one place `gh` is run for the host port (slice 110 design, D5)."""

from __future__ import annotations

from agent_pr_responder.host.credentials import HostCredentials
from agent_pr_responder.process import GH_ENV_OVERRIDES, CommandResult, CommandRunner

GH_TIMEOUT_SECONDS = 60


class GhRunner:
    """A command runner with the credentials every `gh` call needs."""

    def __init__(self, runner: CommandRunner, credentials: HostCredentials) -> None:
        """Run `gh` through `runner`, signed in by `credentials`."""
        self._runner = runner
        self._credentials = credentials

    def run(self, argv: list[str]) -> CommandResult:
        """Run one `gh` call, with prompts, banners and colour off.

        Raises:
            The runner's errors.
        """
        env = {**self._credentials.environment(), **GH_ENV_OVERRIDES}
        return self._runner.run(argv, timeout=GH_TIMEOUT_SECONDS, env=env)
