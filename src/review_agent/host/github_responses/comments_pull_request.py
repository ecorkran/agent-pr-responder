"""The pull request of the comments query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.comment_node import CommentNode
from review_agent.host.github_responses.connection import Connection


class CommentsPullRequest(BaseModel):
    """`pullRequest { comments }`."""

    comments: Connection[CommentNode]
