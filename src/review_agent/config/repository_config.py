"""One repository's section of the configuration file."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, field_validator


class RepositoryConfig(BaseModel):
    """The keys of one `[repositories."host/owner/name"]` table."""

    model_config = ConfigDict(extra="forbid")

    reviewers: list[str] = Field(min_length=1)

    @field_validator("reviewers")
    @classmethod
    def _check_logins(cls, reviewers: list[str]) -> list[str]:
        for login in reviewers:
            if not login or any(character.isspace() for character in login):
                raise ValueError(
                    f"reviewer {login!r} must be non-empty with no whitespace"
                )
        return reviewers
