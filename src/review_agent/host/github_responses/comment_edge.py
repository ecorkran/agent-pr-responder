"""The edge of a new comment."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.comment_node import CommentNode


class CommentEdge(BaseModel):
    """`{ node }`."""

    node: CommentNode
