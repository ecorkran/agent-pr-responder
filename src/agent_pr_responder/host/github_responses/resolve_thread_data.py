"""The `data` of the thread resolve."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.resolve_thread_payload import (
    ResolveThreadPayload,
)


class ResolveThreadData(BaseModel):
    """`data { resolveReviewThread }`."""

    resolveReviewThread: ResolveThreadPayload
