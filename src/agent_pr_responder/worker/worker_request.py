"""What the parent sends the worker child on stdin."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from agent_pr_responder.worker.call_kind import WorkerCallKind


class WorkerRequest(BaseModel):
    """The kind, the profile, the model and the prompt of one worker call."""

    model_config = ConfigDict(extra="forbid")

    kind: WorkerCallKind
    profile: str
    model: str
    prompt: str
