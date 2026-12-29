"""The `worker` table of a repository's section."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class WorkerConfig(BaseModel):
    """Which Squadron profile and model the worker runs, and for how long."""

    model_config = ConfigDict(extra="forbid")

    profile: str = Field(min_length=1)
    model: str = Field(min_length=1)
    timeout_seconds: int = Field(ge=1)
