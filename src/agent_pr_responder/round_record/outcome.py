"""The outcome of the end rule, recorded on a round (slice 104 design, D4)."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    field_validator,
    model_validator,
)

from agent_pr_responder.round_record.outcome_result import OutcomeResult


class Outcome(BaseModel):
    """How a pull request ended: the result, the commit judged and why."""

    model_config = ConfigDict(extra="ignore")

    result: OutcomeResult
    head: str
    reason: str | None = None
    decided_at: AwareDatetime

    @field_validator("decided_at")
    @classmethod
    def _to_utc(cls, value: datetime) -> datetime:
        return value.astimezone(UTC)

    @model_validator(mode="after")
    def _hand_off_has_reason(self) -> Self:
        if self.result == OutcomeResult.HANDED_TO_PERSON and not self.reason:
            raise ValueError(f"an outcome {self.result} needs a reason")
        return self
