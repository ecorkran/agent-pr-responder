"""One round in the round record."""

from __future__ import annotations

from datetime import UTC, datetime

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, field_validator

from agent_pr_responder.round_record.outcome import Outcome
from agent_pr_responder.round_record.round_state import RoundState
from agent_pr_responder.round_record.verdict import Verdict


class Round(BaseModel):
    """One round: the review it answered, the heads, and the verdicts."""

    model_config = ConfigDict(extra="ignore")

    number: int
    state: RoundState
    review_id: str | None = None
    review_submitted_at: AwareDatetime | None = None
    head_before: str
    head_after: str | None = None
    verdicts: dict[str, Verdict] = Field(default_factory=dict[str, Verdict])
    reason: str | None = None
    started_at: AwareDatetime
    # Set when the end rule was applied after this round (slice 104, D4).
    outcome: Outcome | None = None

    @field_validator("review_submitted_at", "started_at")
    @classmethod
    def _to_utc(cls, value: datetime | None) -> datetime | None:
        return None if value is None else value.astimezone(UTC)
