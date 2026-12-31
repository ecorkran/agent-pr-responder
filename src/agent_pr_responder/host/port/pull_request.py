"""A pull request as the host reports it."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.host.port.pull_request_state import PullRequestState
from agent_pr_responder.host.port.repository_permission import RepositoryPermission
from agent_pr_responder.target import PullRequestRef


@dataclass(frozen=True)
class PullRequest:
    """The fields of a pull request agent-pr-responder reads."""

    ref: PullRequestRef
    url: str
    title: str
    state: PullRequestState
    author_login: str | None
    head_ref: str
    head_sha: str
    is_cross_repository: bool
    viewer_permission: RepositoryPermission | None
    id: str
    base_ref: str
    is_draft: bool
    author_is_bot: bool = False
