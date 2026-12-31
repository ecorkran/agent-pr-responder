"""A repository's open pull requests and its settings file, read together."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class OpenPullRequest:
    """What says whether an open pull request is looked at further."""

    url: str
    author_login: str | None
    author_is_bot: bool
    is_draft: bool
    is_cross_repository: bool
    head_sha: str


@dataclass(frozen=True)
class RepositoryPullRequests:
    """The open pull requests, oldest first, and the text of the settings file.

    `settings_text` is of the default branch, and None when it has no such file.
    """

    settings_text: str | None
    pull_requests: tuple[OpenPullRequest, ...]
