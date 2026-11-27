"""What the worker child writes to stdout."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class WorkerResponse(BaseModel):
    """The worker's final message."""

    model_config = ConfigDict(extra="forbid")

    final_message: str
