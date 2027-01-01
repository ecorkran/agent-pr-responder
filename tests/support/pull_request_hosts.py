"""A HostPort over several pull requests, each held by its own RecordingHost."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from agent_pr_responder.config import repository_key
from agent_pr_responder.host.port import (
    ListedPullRequest,
    MergeMethod,
    MergeReadiness,
    Operator,
    PullRequest,
    PullRequestComment,
    PullRequestState,
    RepositoryPullRequests,
    ReviewThread,
    SubmittedReview,
)
from agent_pr_responder.target import PullRequestRef
from tests.support.git_repos import git
from tests.support.recording_host import (
    Failure,
    HostCall,
    HostMethod,
    RecordingHost,
    listing_arguments,
    listing_of,
    open_listing_of,
    record_call,
)
from tests.support.workspace_setup import pull_request


@dataclass
class PullRequestHosts:
    """Routes each call by pull request; answers the listing from what it holds.

    `calls` and `failures` are those of the methods that name no pull
    request. Every other call is recorded on that pull request's host.
    """

    operator: Operator
    origin: Path
    git_env: Mapping[str, str]
    held: dict[PullRequestRef, RecordingHost] = field(
        default_factory=dict[PullRequestRef, RecordingHost]
    )
    calls: list[HostCall] = field(default_factory=list[HostCall])
    failures: list[Failure] = field(default_factory=list[Failure])
    # Whether `operator` is an app.
    writes_as_app: bool = False
    # The settings file of each repository, by lowercased `host/owner/name`.
    settings_texts: dict[str, str] = field(default_factory=dict[str, str])

    def add(
        self, ref: PullRequestRef, host_class: type[RecordingHost] = RecordingHost
    ) -> RecordingHost:
        """Hold a new open pull request with its own pull ref and branch."""
        if any(held.number == ref.number for held in self.held):
            raise AssertionError(f"pull request number {ref.number} is taken")
        env = dict(self.git_env)
        head = git(self.origin, "rev-parse", "HEAD", env=env).strip()
        branch = f"branch-{ref.number}"
        git(self.origin, "update-ref", f"refs/pull/{ref.number}/head", head, env=env)
        git(self.origin, "branch", branch, head, env=env)
        host = host_class(
            self.operator,
            pull_request(head, ref, head_ref=branch),
            origin=self.origin,
            git_env=self.git_env,
            writes_as_app=self.writes_as_app,
        )
        self.held[ref] = host
        return host

    def fail(
        self,
        method: HostMethod,
        error: BaseException,
        *,
        on_call: int = 1,
        after: bool = False,
    ) -> None:
        """Script one failure of a method that names no pull request."""
        self.failures.append(Failure(method, error, on_call, after))

    def identify_operator(self, host: str) -> Operator:
        call = HostCall(HostMethod.IDENTIFY_OPERATOR, (host,))
        return record_call(self.calls, self.failures, call, lambda: self.operator)

    def list_open_pull_requests(self, host: str) -> list[str]:
        def listed() -> list[str]:
            return [
                held.pull_request.url
                for ref, held in self.held.items()
                if ref.host == host and held.pull_request.state is PullRequestState.OPEN
            ]

        call = HostCall(HostMethod.LIST_OPEN_PULL_REQUESTS, (host,))
        return record_call(self.calls, self.failures, call, listed)

    def list_pull_requests(
        self,
        host: str,
        owner: str,
        name: str,
        author_login: str | None,
        opened_since: date | None = None,
    ) -> list[ListedPullRequest]:
        def listed() -> list[ListedPullRequest]:
            return [
                match
                for held in self.held.values()
                for match in listing_of(
                    held.pull_request, host, owner, name, author_login
                )
            ]

        call = HostCall(
            HostMethod.LIST_PULL_REQUESTS,
            listing_arguments(host, owner, name, author_login, opened_since),
        )
        return record_call(self.calls, self.failures, call, listed)

    def read_repository_pull_requests(
        self, host: str, owner: str, name: str, settings_path: str
    ) -> RepositoryPullRequests:
        key = f"{host}/{owner}/{name}".lower()

        def read() -> RepositoryPullRequests:
            return RepositoryPullRequests(
                self.settings_texts.get(key),
                tuple(
                    listed
                    for ref, held in self.held.items()
                    if repository_key(ref) == key
                    for listed in open_listing_of(held.pull_request)
                ),
            )

        call = HostCall(
            HostMethod.READ_REPOSITORY_PULL_REQUESTS, (host, owner, name, settings_path)
        )
        return record_call(self.calls, self.failures, call, read)

    def read_settings_file(
        self, host: str, owner: str, name: str, settings_path: str
    ) -> str | None:
        call = HostCall(
            HostMethod.READ_SETTINGS_FILE, (host, owner, name, settings_path)
        )
        key = f"{host}/{owner}/{name}".lower()
        return record_call(
            self.calls, self.failures, call, lambda: self.settings_texts.get(key)
        )

    def read_pull_request(self, ref: PullRequestRef) -> PullRequest:
        return self._of(ref).read_pull_request(ref)

    def read_review_threads(self, ref: PullRequestRef) -> list[ReviewThread]:
        return self._of(ref).read_review_threads(ref)

    def read_comments(self, ref: PullRequestRef) -> list[PullRequestComment]:
        return self._of(ref).read_comments(ref)

    def read_reviews(self, ref: PullRequestRef) -> list[SubmittedReview]:
        return self._of(ref).read_reviews(ref)

    def read_branch_head(self, ref: PullRequestRef, branch: str) -> str | None:
        return self._of(ref).read_branch_head(ref, branch)

    def read_merge_readiness(self, ref: PullRequestRef) -> MergeReadiness:
        return self._of(ref).read_merge_readiness(ref)

    def pushes_bring_review(self, pull_request: PullRequest) -> bool:
        return self._of(pull_request.ref).pushes_bring_review(pull_request)

    def check_can_request_copilot(self) -> None:
        call = HostCall(HostMethod.CHECK_CAN_REQUEST_COPILOT, ())
        record_call(self.calls, self.failures, call, lambda: None)

    def reply_to_thread(self, ref: PullRequestRef, thread_id: str, body: str) -> None:
        self._of(ref).reply_to_thread(ref, thread_id, body)

    def resolve_thread(self, ref: PullRequestRef, thread_id: str) -> None:
        self._of(ref).resolve_thread(ref, thread_id)

    def create_comment(
        self, ref: PullRequestRef, pull_request_id: str, body: str
    ) -> PullRequestComment:
        return self._of(ref).create_comment(ref, pull_request_id, body)

    def update_comment(self, ref: PullRequestRef, comment_id: str, body: str) -> None:
        self._of(ref).update_comment(ref, comment_id, body)

    def request_review(self, ref: PullRequestRef, reviewer: str) -> None:
        self._of(ref).request_review(ref, reviewer)

    def merge(self, ref: PullRequestRef, method: MergeMethod, head_sha: str) -> None:
        self._of(ref).merge(ref, method, head_sha)

    def _of(self, ref: PullRequestRef) -> RecordingHost:
        if ref not in self.held:
            raise AssertionError(f"no pull request {ref} is held")
        return self.held[ref]
