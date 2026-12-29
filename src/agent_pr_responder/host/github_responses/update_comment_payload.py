"""The payload of the comment update."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.id_node import IdNode


class UpdateCommentPayload(BaseModel):
    """`{ issueComment }`."""

    issueComment: IdNode
