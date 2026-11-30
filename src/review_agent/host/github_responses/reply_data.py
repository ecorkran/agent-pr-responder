"""The `data` of the thread reply."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.reply_payload import ReplyPayload


class ReplyData(BaseModel):
    """`data { addPullRequestReviewThreadReply }`."""

    addPullRequestReviewThreadReply: ReplyPayload
