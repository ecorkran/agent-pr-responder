"""The reads and writes agent-pr-responder makes on a code host."""

from __future__ import annotations

from datetime import date
from typing import Protocol

from agent_pr_responder.host.port.listed_pull_request import ListedPullRequest
from agent_pr_responder.host.port.merge_method import MergeMethod
from agent_pr_responder.host.port.merge_readiness import MergeReadiness
from agent_pr_responder.host.port.operator import Operator
from agent_pr_responder.host.port.pull_request import PullRequest
from agent_pr_responder.host.port.pull_request_comment import PullRequestComment
from agent_pr_responder.host.port.repository_pull_requests import (
    RepositoryPullRequests,
)
from agent_pr_responder.host.port.review_thread import ReviewThread
from agent_pr_responder.host.port.submitted_review import SubmittedReview
from agent_pr_responder.target import PullRequestRef


class HostPort(Protocol):
    """A code host, as agent-pr-responder uses it."""

    def identify_operator(self, host: str) -> Operator:
        """Return the login signed in to `host`."""
        ...

    def list_open_pull_requests(self, host: str) -> list[str]:
        """Return the URLs of the operator's open pull requests on `host`."""
        ...

    def list_pull_requests(
        self,
        host: str,
        owner: str,
        name: str,
        author_login: str | None,
        opened_since: date | None = None,
    ) -> list[ListedPullRequest]:
        """Return every pull request `author_login` opened in `owner/name`.

        Every state; the repository is one on `host`. Without an author it is
        everybody's, and with a day only what was opened on it or later.
        """
        ...

    def read_repository_pull_requests(
        self, host: str, owner: str, name: str, settings_path: str
    ) -> RepositoryPullRequests:
        """Return the open pull requests of `owner/name` and its settings file.

        Whoever opened them, oldest first; the file is the default branch's.
        """
        ...

    def read_settings_file(
        self, host: str, owner: str, name: str, settings_path: str
    ) -> str | None:
        """Return the settings file of the default branch, or None without one."""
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

    def read_merge_readiness(self, ref: PullRequestRef) -> MergeReadiness:
        """Return the merge state and check state of the pull request's head."""
        ...

    def pushes_bring_review(self, pull_request: PullRequest) -> bool:
        """Whether the host asks for a review on each push to the pull request."""
        ...

    def check_can_request_copilot(self) -> None:
        """Raise when a review by Copilot cannot be requested from here."""
        ...

    def reply_to_thread(self, ref: PullRequestRef, thread_id: str, body: str) -> None:
        """Post `body` as a reply on the review thread."""
        ...

    def resolve_thread(self, ref: PullRequestRef, thread_id: str) -> None:
        """Mark the review thread resolved."""
        ...

    def create_comment(
        self, ref: PullRequestRef, pull_request_id: str, body: str
    ) -> PullRequestComment:
        """Post a top-level comment and return it."""
        ...

    def update_comment(self, ref: PullRequestRef, comment_id: str, body: str) -> None:
        """Replace the body of a top-level comment."""
        ...

    def request_review(self, ref: PullRequestRef, reviewer: str) -> None:
        """Ask `reviewer` to review the pull request, again if they already did."""
        ...

    def merge(self, ref: PullRequestRef, method: MergeMethod, head_sha: str) -> None:
        """Merge the pull request with `method`, only if its head is `head_sha`."""
        ...
