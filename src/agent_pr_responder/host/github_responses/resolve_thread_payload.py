"""The payload of the thread resolve."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.id_node import IdNode


class ResolveThreadPayload(BaseModel):
    """`{ thread }`."""

    thread: IdNode
