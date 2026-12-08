"""The payload of the new comment."""

from __future__ import annotations

from pydantic import BaseModel

from agent_review.host.github_responses.comment_edge import CommentEdge


class AddCommentPayload(BaseModel):
    """`{ commentEdge }`."""

    commentEdge: CommentEdge
