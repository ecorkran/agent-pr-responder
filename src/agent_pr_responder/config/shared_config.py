"""The `shared` table: what a shared instance's owner decides (slice 110, D1)."""

from __future__ import annotations

from typing import Annotated, Self

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from agent_pr_responder.config.own_review_placeholder import OwnReviewCommand
from agent_pr_responder.config.repository_keys import check_repository_keys
from agent_pr_responder.config.worker_config import WorkerConfig

SHARED_KEY = "shared"
SHARED_REPOSITORIES_KEY = f"{SHARED_KEY}.repositories"
MODELS_KEY = f"{SHARED_KEY}.models"

EnvironmentName = Annotated[str, Field(pattern=r"^[A-Za-z_][A-Za-z0-9_]*$")]


class SharedRepositoryConfig(BaseModel):
    """What the service allows one repository; the rest is in its settings file."""

    model_config = ConfigDict(extra="forbid")

    daily_jobs: int = Field(ge=1)


class SharedConfig(BaseModel):
    """What protects the service and what costs money. A team cannot change it."""

    model_config = ConfigDict(extra="forbid")

    default_model: str
    # The names of the variables that carry the model's sign-in, never a value.
    model_env: list[EnvironmentName]
    command_timeout_seconds: int = Field(ge=1)
    crashed_round_age_seconds: int = Field(ge=1)
    own_review: OwnReviewCommand | None = None
    models: dict[str, WorkerConfig] = Field(min_length=1)
    # Keyed as written: the names go into requests to the host.
    repositories: dict[str, SharedRepositoryConfig] = Field(min_length=1)

    @field_validator("repositories", mode="before")
    @classmethod
    def _check_keys(cls, value: object) -> object:
        return check_repository_keys(value, SHARED_REPOSITORIES_KEY)

    @model_validator(mode="after")
    def _check_default_model(self) -> Self:
        if self.default_model not in self.models:
            raise ValueError(
                f"default_model {self.default_model!r} is not in {MODELS_KEY}, "
                f"which has {', '.join(self.models)}"
            )
        return self

    def repository(self, key: str) -> SharedRepositoryConfig | None:
        """The section of `host/owner/name` in any letter case, or None."""
        wanted = key.lower()
        return next(
            (
                section
                for written, section in self.repositories.items()
                if written.lower() == wanted
            ),
            None,
        )
