"""The data of the query for a repository's open pull requests."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.author import Author
from agent_pr_responder.host.github_responses.connection import Connection
from agent_pr_responder.host.github_responses.settings_file_data import (
    SettingsFileRepository,
)


class RepositoryPullRequestNode(BaseModel):
    """One open pull request; `author` is null for a deleted user."""

    url: str
    author: Author | None
    isDraft: bool
    isCrossRepository: bool
    headRefOid: str


class RepositoryPullRequestsRepository(SettingsFileRepository):
    """`repository { object pullRequests }`."""

    pullRequests: Connection[RepositoryPullRequestNode]


class RepositoryPullRequestsData(BaseModel):
    """`data { repository }`; `repository` is null when not found."""

    repository: RepositoryPullRequestsRepository | None
