"""What running one of a round's commands gave (design D11)."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.round.command_step import CommandStep

FIRST_ATTEMPT = 1
SECOND_ATTEMPT = 2


@dataclass(frozen=True)
class CommandOutcome:
    """The command, its exit code or the problem, its output's end, and its run.

    `attempt` is 1 for a check's first run and 2 for its run after the
    worker's pass; the setup command and the own review run once.
    """

    command: tuple[str, ...]
    step: CommandStep
    attempt: int
    exit_code: int | None
    problem: str | None
    output: str

    @property
    def failed(self) -> bool:
        """A non-zero exit, or a problem."""
        return self.problem is not None or self.exit_code != 0

    @property
    def text(self) -> str:
        """The command as one line."""
        return " ".join(self.command)
