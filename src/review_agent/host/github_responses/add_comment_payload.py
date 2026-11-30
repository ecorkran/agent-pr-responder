"""The payload of the new comment."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.comment_edge import CommentEdge


class AddCommentPayload(BaseModel):
    """`{ commentEdge }`."""

    commentEdge: CommentEdge
