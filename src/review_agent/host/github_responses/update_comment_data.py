"""The `data` of the comment update."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.update_comment_payload import (
    UpdateCommentPayload,
)


class UpdateCommentData(BaseModel):
    """`data { updateIssueComment }`."""

    updateIssueComment: UpdateCommentPayload
