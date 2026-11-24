"""The repository object of every pull-request query."""

from __future__ import annotations

from pydantic import BaseModel


class Repository[PullRequestT](BaseModel):
    """`repository { pullRequest }`; `pullRequest` is null when not found."""

    pullRequest: PullRequestT | None
