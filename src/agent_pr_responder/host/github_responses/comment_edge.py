"""The edge of a new comment."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.comment_node import CommentNode


class CommentEdge(BaseModel):
    """`{ node }`."""

    node: CommentNode
