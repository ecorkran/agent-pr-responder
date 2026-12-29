"""The comments of a review, as the reviews query asks for them."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.review_comment_node import (
    ReviewCommentNode,
)


class ReviewComments(BaseModel):
    """`comments(first: 1) { nodes }`; it has no page info."""

    nodes: list[ReviewCommentNode]
