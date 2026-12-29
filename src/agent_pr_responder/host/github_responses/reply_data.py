"""The `data` of the thread reply."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.reply_payload import ReplyPayload


class ReplyData(BaseModel):
    """`data { addPullRequestReviewThreadReply }`."""

    addPullRequestReviewThreadReply: ReplyPayload
