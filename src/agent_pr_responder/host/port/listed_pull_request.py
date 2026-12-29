"""A pull request as a listing of one author's pull requests gives it."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.host.port.pull_request_state import PullRequestState


@dataclass(frozen=True)
class ListedPullRequest:
    """The URL and state of one pull request in a listing."""

    url: str
    state: PullRequestState
