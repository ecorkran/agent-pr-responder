"""The `watch` table of the configuration file."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

POLL_SECONDS_KEY = "watch.poll_seconds"


class WatchConfig(BaseModel):
    """How the watcher polls."""

    model_config = ConfigDict(extra="forbid")

    poll_seconds: int = Field(ge=1)
