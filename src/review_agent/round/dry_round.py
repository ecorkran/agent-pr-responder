"""What a dry run of a round gave."""

from __future__ import annotations

from dataclasses import dataclass

from review_agent.findings import Finding
from review_agent.review_state import ReviewState
from review_agent.round.command_outcome import CommandOutcome
from review_agent.round.prepared_round import PreparedRound


@dataclass(frozen=True)
class DryRound:
    """The state read, the unanswered findings, the setup and the prepared round.

    `setup` is none when no setup command is configured or nothing was run;
    `prepared` is none when there was nothing to answer.
    """

    state: ReviewState
    findings: tuple[Finding, ...]
    setup: CommandOutcome | None
    prepared: PreparedRound | None
