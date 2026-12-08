"""A paged list."""

from __future__ import annotations

from pydantic import BaseModel

from agent_review.host.github_responses.page_info import PageInfo


class Connection[NodeT](BaseModel):
    """`{ pageInfo nodes }` of a list GitHubHost pages."""

    pageInfo: PageInfo
    nodes: list[NodeT]
