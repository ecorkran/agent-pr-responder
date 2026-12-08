"""The payload of the thread reply."""

from __future__ import annotations

from pydantic import BaseModel

from agent_review.host.github_responses.id_node import IdNode


class ReplyPayload(BaseModel):
    """`{ comment }`."""

    comment: IdNode
