"""The reads review-agent makes from a code host."""

from __future__ import annotations

from typing import Protocol

from review_agent.host.port.operator import Operator
from review_agent.host.port.pull_request import PullRequest
from review_agent.host.port.pull_request_comment import PullRequestComment
from review_agent.host.port.review_thread import ReviewThread
from review_agent.host.port.submitted_review import SubmittedReview
from review_agent.target import PullRequestRef


class HostPort(Protocol):
    """A code host, as review-agent reads it."""

    def identify_operator(self, host: str) -> Operator:
        """Return the login signed in to `host`."""
        ...

    def read_pull_request(self, ref: PullRequestRef) -> PullRequest:
        """Return the pull request `ref` names."""
        ...

    def read_review_threads(self, ref: PullRequestRef) -> list[ReviewThread]:
        """Return every review thread of the pull request, with its comments."""
        ...

    def read_comments(self, ref: PullRequestRef) -> list[PullRequestComment]:
        """Return every top-level comment of the pull request."""
        ...

    def read_reviews(self, ref: PullRequestRef) -> list[SubmittedReview]:
        """Return every submitted review of the pull request."""
        ...

    def read_branch_head(self, ref: PullRequestRef, branch: str) -> str | None:
        """Return the commit `branch` points at, or None when there is no branch."""
        ...
