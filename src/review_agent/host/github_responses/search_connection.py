"""A paged search result."""

from __future__ import annotations

from review_agent.host.github_responses.connection import Connection


class SearchConnection[NodeT](Connection[NodeT]):
    """`{ issueCount pageInfo nodes }` of a search; the count is of every match."""

    issueCount: int
