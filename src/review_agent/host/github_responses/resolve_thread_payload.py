"""The payload of the thread resolve."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.id_node import IdNode


class ResolveThreadPayload(BaseModel):
    """`{ thread }`."""

    thread: IdNode
