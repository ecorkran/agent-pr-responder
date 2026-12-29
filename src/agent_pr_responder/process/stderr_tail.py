"""The end of a child's stderr, for an error message."""

from __future__ import annotations

from agent_pr_responder.process.command_result import CommandResult

STDERR_TAIL_CHARACTERS = 4000


def stderr_tail(result: CommandResult) -> str:
    """The last `STDERR_TAIL_CHARACTERS` characters of the child's stderr."""
    return result.stderr[-STDERR_TAIL_CHARACTERS:]
