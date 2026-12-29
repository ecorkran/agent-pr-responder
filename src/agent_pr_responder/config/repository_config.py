"""One repository's section of the configuration file."""

from __future__ import annotations

from typing import Self

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from agent_pr_responder.config.command import Command
from agent_pr_responder.config.merge_off import MergeOff
from agent_pr_responder.config.own_review_placeholder import (
    PLACEHOLDER_PATTERN,
    OwnReviewPlaceholder,
)
from agent_pr_responder.config.worker_config import WorkerConfig
from agent_pr_responder.host.port import MergeMethod

MERGE_METHOD_KEY = "merge_method"
MERGE_METHOD_VALUES = tuple(method.value for method in MergeMethod)
SECTION_MERGE_VALUES = (*MERGE_METHOD_VALUES, MergeOff.NONE.value)


class RepositoryConfig(BaseModel):
    """The keys of one `[repositories."host/owner/name"]` table."""

    model_config = ConfigDict(extra="forbid")

    # Empty is for a repository only Squadron reviews (slice 108, D6).
    reviewers: list[str]
    round_limit: int = Field(ge=1)
    checks: list[Command] = Field(min_length=1)
    command_timeout_seconds: int = Field(ge=1)
    crashed_round_age_seconds: int = Field(ge=1)
    worker: WorkerConfig
    setup: Command | None = None
    own_review: Command | None = None
    request_review_from: str | None = None
    request_review: bool | None = None
    # Absent here and at the top of the file, or "none": the agent may not
    # merge. A method says it may, and how (slice 104, D3). `Config` copies
    # the top-level value into a section that does not set its own.
    merge_method: MergeMethod | MergeOff | None = None

    @property
    def merge_by(self) -> MergeMethod | None:
        """The method the agent merges by, or None where it may not merge."""
        if isinstance(self.merge_method, MergeMethod):
            return self.merge_method
        return None

    @field_validator("merge_method", mode="before")
    @classmethod
    def _check_merge_value(cls, value: object) -> object:
        # One message naming every value, instead of one per member of the union.
        if value is None or value in SECTION_MERGE_VALUES:
            return value
        values = ", ".join(f"'{allowed}'" for allowed in SECTION_MERGE_VALUES)
        raise ValueError(f"Input should be one of {values}")

    @field_validator("reviewers")
    @classmethod
    def _check_logins(cls, reviewers: list[str]) -> list[str]:
        for login in reviewers:
            _check_login(login)
        return reviewers

    @field_validator("request_review_from")
    @classmethod
    def _check_requested_login(cls, login: str | None) -> str | None:
        if login is not None:
            _check_login(login)
        return login

    @model_validator(mode="after")
    def _check_review_request(self) -> Self:
        if self.request_review and self.request_review_from is None:
            raise ValueError("request_review = true needs request_review_from")
        return self

    @field_validator("own_review")
    @classmethod
    def _check_placeholders(cls, own_review: list[str] | None) -> list[str] | None:
        if own_review is None:
            return None
        allowed = {placeholder.value for placeholder in OwnReviewPlaceholder}
        for argument in own_review:
            for name in PLACEHOLDER_PATTERN.findall(argument):
                if name not in allowed:
                    raise ValueError(
                        f"unknown placeholder {{{name}}}; allowed: "
                        + ", ".join(f"{{{known}}}" for known in sorted(allowed))
                    )
        return own_review


def _check_login(login: str) -> None:
    """Refuse a reviewer that is empty or holds whitespace."""
    if not login or any(character.isspace() for character in login):
        raise ValueError(f"reviewer {login!r} must be non-empty with no whitespace")
