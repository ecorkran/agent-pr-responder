"""The pull request of the comments query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.comment_node import CommentNode
from agent_pr_responder.host.github_responses.connection import Connection


class CommentsPullRequest(BaseModel):
    """`pullRequest { comments }`."""

    comments: Connection[CommentNode]
