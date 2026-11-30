"""The `data` of the new comment."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.add_comment_payload import AddCommentPayload


class AddCommentData(BaseModel):
    """`data { addComment }`."""

    addComment: AddCommentPayload
