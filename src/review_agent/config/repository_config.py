"""One repository's section of the configuration file."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, field_validator

from review_agent.config.command import Command
from review_agent.config.own_review_placeholder import (
    PLACEHOLDER_PATTERN,
    OwnReviewPlaceholder,
)
from review_agent.config.worker_config import WorkerConfig


class RepositoryConfig(BaseModel):
    """The keys of one `[repositories."host/owner/name"]` table."""

    model_config = ConfigDict(extra="forbid")

    reviewers: list[str] = Field(min_length=1)
    round_limit: int = Field(ge=1)
    checks: list[Command] = Field(min_length=1)
    command_timeout_seconds: int = Field(ge=1)
    worker: WorkerConfig
    setup: Command | None = None
    own_review: Command | None = None

    @field_validator("reviewers")
    @classmethod
    def _check_logins(cls, reviewers: list[str]) -> list[str]:
        for login in reviewers:
            if not login or any(character.isspace() for character in login):
                raise ValueError(
                    f"reviewer {login!r} must be non-empty with no whitespace"
                )
        return reviewers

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
