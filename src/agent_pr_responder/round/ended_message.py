"""The refusal for a pull request the end rule has already ended (slice 104, D5)."""

from __future__ import annotations

from agent_pr_responder.round_record import OutcomeResult


def pull_request_ended(result: OutcomeResult) -> str:
    """The reason no round and no second end applies after `result`."""
    return f"the pull request ended: {result}"
