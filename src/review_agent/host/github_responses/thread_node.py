"""A review thread."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.connection import Connection
from review_agent.host.github_responses.thread_comment_node import ThreadCommentNode


class ThreadNode(BaseModel):
    """`{ id isResolved isOutdated path line comments }`."""

    id: str
    isResolved: bool
    isOutdated: bool
    path: str
    line: int | None
    comments: Connection[ThreadCommentNode]
