"""What a real round wrote, filled in as each write succeeds."""

from __future__ import annotations

from dataclasses import dataclass, field

from agent_pr_responder.errors import AgentPrResponderError
from agent_pr_responder.round.review_request_decision import ReviewRequestDecision
from agent_pr_responder.round.write_kind import WriteKind
from agent_pr_responder.round_record import Round


@dataclass
class WrittenRound:
    """The writes made, in order, and what the report needs to name them.

    The caller creates it, so it holds the writes made when an error is raised.
    `round` is what a hand-off keeps: the verdicts once written as started, and
    `head_after` once pushed; a state other than started means the record holds
    the round's last state. `record_url` is the record comment's URL;
    `record_error` is why the hand-off could not be written.
    """

    writes: list[WriteKind] = field(default_factory=list[WriteKind])
    commit: str | None = None
    replied: int = 0
    resolved: int = 0
    review_request: ReviewRequestDecision | None = None
    hand_off_reason: str | None = None
    record_url: str | None = None
    record_error: AgentPrResponderError | None = None
    round: Round | None = None

    def wrote_record(self, round_: Round, url: str | None) -> None:
        """Note that the record now holds `round_`, in the comment at `url`."""
        self.round = round_
        self.record_url = url

    def count_reply(self) -> None:
        """Count one reply; all replies are one entry in `writes`."""
        if self.replied == 0:
            self.writes.append(WriteKind.REPLIES)
        self.replied += 1
