"""The `data` of every pull-request query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.repository import Repository


class RepositoryData[PullRequestT](BaseModel):
    """`data { repository }`; `repository` is null when not found."""

    repository: Repository[PullRequestT] | None
