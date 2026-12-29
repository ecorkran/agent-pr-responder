"""The `data` of the comment update."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.update_comment_payload import (
    UpdateCommentPayload,
)


class UpdateCommentData(BaseModel):
    """`data { updateIssueComment }`."""

    updateIssueComment: UpdateCommentPayload
