"""What the list comment holds for programs (slice 110 design, API Contracts)."""

from __future__ import annotations

from enum import StrEnum

from pydantic import AwareDatetime, BaseModel, ConfigDict, field_validator

from agent_pr_responder.listing.list_verdict import ListVerdict

SCHEMA_VERSION = 1


class ListState(StrEnum):
    """How far the judging of a review is."""

    STARTED = "started"
    DONE = "done"
    FAILED = "failed"


class ListedFinding(BaseModel):
    """One judged finding."""

    model_config = ConfigDict(extra="ignore", frozen=True)

    thread_id: str
    url: str
    path: str
    line: int | None
    verdict: ListVerdict
    # None where the comment had no room for it.
    explanation: str | None
    suggestion: str | None


class ListRecord(BaseModel):
    """The last review that was judged, and what came of it."""

    model_config = ConfigDict(extra="ignore", frozen=True)

    schema_version: int = SCHEMA_VERSION
    state: ListState
    # None only where nothing has been judged yet, so any review is due.
    review_id: str | None
    head: str
    started_at: AwareDatetime
    failure: str | None = None
    # Findings the comment had no room for at all.
    left_out: int = 0
    findings: tuple[ListedFinding, ...] = ()

    @field_validator("schema_version")
    @classmethod
    def _check_version(cls, version: int) -> int:
        if version != SCHEMA_VERSION:
            raise ValueError(f"schema_version must be {SCHEMA_VERSION}")
        return version
