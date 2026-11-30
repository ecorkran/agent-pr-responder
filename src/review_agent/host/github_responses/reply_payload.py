"""The payload of the thread reply."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.id_node import IdNode


class ReplyPayload(BaseModel):
    """`{ comment }`."""

    comment: IdNode
