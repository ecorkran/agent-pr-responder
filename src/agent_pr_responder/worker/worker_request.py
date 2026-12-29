"""What the parent sends the worker child on stdin."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class WorkerRequest(BaseModel):
    """The profile, the model and the prompt of one worker call."""

    model_config = ConfigDict(extra="forbid")

    profile: str
    model: str
    prompt: str
