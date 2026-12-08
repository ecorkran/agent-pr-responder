"""What one run of a round gave."""

from __future__ import annotations

from dataclasses import dataclass

from agent_review.errors import AgentReviewError
from agent_review.findings import Finding, FindingSelection
from agent_review.host.port import SubmittedReview
from agent_review.round.command_outcome import CommandOutcome
from agent_review.round.prepared_round import PreparedRound
from agent_review.round.review_request_decision import ReviewRequestDecision
from agent_review.round.written_round import WrittenRound
from agent_review.round_context import RoundContext


@dataclass(frozen=True)
class RoundRun:
    """What was read, prepared and written, or in a dry run would be written.

    `selection` is none when the run ended before the findings were read.
    `review` is the answered review. `setup` is none when no setup command is
    configured or none was run. `prepared` is none when no worktree was
    prepared. `written` is none in a dry run. `failure` is the error a real
    run recorded and did not raise. `review_request` is the decision a dry run
    prints; a real run's is in `written`.
    """

    context: RoundContext
    selection: FindingSelection | None
    findings: tuple[Finding, ...]
    review: SubmittedReview | None
    setup: CommandOutcome | None
    prepared: PreparedRound | None
    written: WrittenRound | None
    failure: AgentReviewError | None
    review_request: ReviewRequestDecision | None
