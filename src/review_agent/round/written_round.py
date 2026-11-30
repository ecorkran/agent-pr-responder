"""What a real round wrote, filled in as each write succeeds."""

from __future__ import annotations

from dataclasses import dataclass, field

from review_agent.errors import ReviewAgentError
from review_agent.round.review_request_decision import ReviewRequestDecision
from review_agent.round.write_kind import WriteKind


@dataclass
class WrittenRound:
    """The writes made, in order, and what the report needs to name them.

    The caller creates it, so it holds the writes made when an error is raised.
    `record_url` is the record comment's URL; `record_error` is why the
    hand-off could not be written.
    """

    writes: list[WriteKind] = field(default_factory=list[WriteKind])
    commit: str | None = None
    replied: int = 0
    resolved: int = 0
    review_request: ReviewRequestDecision | None = None
    hand_off_reason: str | None = None
    record_url: str | None = None
    record_error: ReviewAgentError | None = None

    def count_reply(self) -> None:
        """Count one reply; all replies are one entry in `writes`."""
        if self.replied == 0:
            self.writes.append(WriteKind.REPLIES)
        self.replied += 1
