"""The pull request of the reviews query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.connection import Connection
from review_agent.host.github_responses.review_node import ReviewNode


class ReviewsPullRequest(BaseModel):
    """`pullRequest { reviews }`."""

    reviews: Connection[ReviewNode]
