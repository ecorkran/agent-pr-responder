"""A HostPort held in memory, recording every call and applying every write."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field, replace
from datetime import date
from enum import StrEnum
from pathlib import Path

from agent_pr_responder.host.port import (
    ListedPullRequest,
    MergeMethod,
    MergeReadiness,
    OpenPullRequest,
    Operator,
    PullRequest,
    PullRequestComment,
    PullRequestState,
    RepositoryPullRequests,
    ReviewThread,
    SubmittedReview,
    ThreadComment,
)
from agent_pr_responder.participants import Participants
from agent_pr_responder.target import PullRequestRef
from tests.support.findings import CREATED_AT
from tests.support.git_repos import git


class HostMethod(StrEnum):
    """The methods of `HostPort`."""

    IDENTIFY_OPERATOR = "identify_operator"
    LIST_OPEN_PULL_REQUESTS = "list_open_pull_requests"
    LIST_PULL_REQUESTS = "list_pull_requests"
    READ_REPOSITORY_PULL_REQUESTS = "read_repository_pull_requests"
    READ_SETTINGS_FILE = "read_settings_file"
    READ_PULL_REQUEST = "read_pull_request"
    READ_REVIEW_THREADS = "read_review_threads"
    READ_COMMENTS = "read_comments"
    READ_REVIEWS = "read_reviews"
    READ_BRANCH_HEAD = "read_branch_head"
    READ_MERGE_READINESS = "read_merge_readiness"
    PUSHES_BRING_REVIEW = "pushes_bring_review"
    CHECK_CAN_REQUEST_COPILOT = "check_can_request_copilot"
    REPLY_TO_THREAD = "reply_to_thread"
    RESOLVE_THREAD = "resolve_thread"
    CREATE_COMMENT = "create_comment"
    UPDATE_COMMENT = "update_comment"
    REQUEST_REVIEW = "request_review"
    MERGE = "merge"


WRITE_METHODS = frozenset(
    {
        HostMethod.REPLY_TO_THREAD,
        HostMethod.RESOLVE_THREAD,
        HostMethod.CREATE_COMMENT,
        HostMethod.UPDATE_COMMENT,
        HostMethod.REQUEST_REVIEW,
        HostMethod.MERGE,
    }
)


def listing_of(
    pull_request: PullRequest,
    host: str,
    owner: str,
    name: str,
    author_login: str | None,
) -> list[ListedPullRequest]:
    """The pull request as a listing gives it, if the repository (any case) matches."""
    ref = pull_request.ref
    same_repository = (ref.host, ref.owner.lower(), ref.repository.lower()) == (
        host,
        owner.lower(),
        name.lower(),
    )
    if same_repository and author_login in (None, pull_request.author_login):
        return [ListedPullRequest(pull_request.url, pull_request.state)]
    return []


def listing_arguments(
    host: str,
    owner: str,
    name: str,
    author_login: str | None,
    opened_since: date | None,
) -> tuple[object, ...]:
    """The arguments of a listing, the day only where one was given."""
    asked = (host, owner, name, author_login)
    return asked if opened_since is None else (*asked, opened_since)


def open_listing_of(pull_request: PullRequest) -> list[OpenPullRequest]:
    """The pull request as a repository's listing gives it, if it is open."""
    if pull_request.state is not PullRequestState.OPEN:
        return []
    return [
        OpenPullRequest(
            pull_request.url,
            pull_request.author_login,
            pull_request.author_is_bot,
            pull_request.is_draft,
            pull_request.is_cross_repository,
            pull_request.head_sha,
        )
    ]


@dataclass(frozen=True)
class HostCall:
    """One call and its arguments, without `ref`."""

    method: HostMethod
    arguments: tuple[object, ...]


@dataclass(frozen=True)
class Failure:
    """Raise `error` on the nth call of `method`, before or after it applies."""

    method: HostMethod
    error: BaseException
    on_call: int
    after: bool


def record_call[T](
    calls: list[HostCall],
    failures: list[Failure],
    call: HostCall,
    apply: Callable[[], T],
) -> T:
    """Record `call` in `calls`, apply it, and raise a failure scripted for it."""
    calls.append(call)
    number = sum(1 for made in calls if made.method is call.method)
    due = [
        failure
        for failure in failures
        if failure.method is call.method and failure.on_call == number
    ]
    if due and not due[0].after:
        raise due[0].error
    value = apply()
    if due:
        raise due[0].error
    return value


@dataclass
class RecordingHost:
    """The pull request's state on a host, as one test sets it up.

    A branch's head comes from `branch_heads` when it names the branch, else
    from the repository at `origin`.
    """

    operator: Operator
    pull_request: PullRequest
    comments: list[PullRequestComment] = field(default_factory=list[PullRequestComment])
    threads: list[ReviewThread] = field(default_factory=list[ReviewThread])
    reviews: list[SubmittedReview] = field(default_factory=list[SubmittedReview])
    origin: Path | None = None
    git_env: Mapping[str, str] | None = None
    branch_heads: dict[str, str | None] = field(default_factory=dict[str, str | None])
    brings_review: bool = False
    # What `read_merge_readiness` returns; a read with None is a test's mistake.
    readiness: MergeReadiness | None = None
    # Whether `merge` leaves the pull request merged (False: accepted, not done).
    merge_applies: bool = True
    # The settings file on the default branch; None when there is none.
    settings_text: str | None = None
    # Whether `operator` is an app: what it writes is then a bot's.
    writes_as_app: bool = False
    review_requests: list[str] = field(default_factory=list[str])
    calls: list[HostCall] = field(default_factory=list[HostCall])
    failures: list[Failure] = field(default_factory=list[Failure])

    def fail(
        self,
        method: HostMethod,
        error: BaseException,
        *,
        on_call: int = 1,
        after: bool = False,
    ) -> None:
        """Script one failure."""
        self.failures.append(Failure(method, error, on_call, after))

    def methods(self) -> list[HostMethod]:
        """The methods called, in order."""
        return [call.method for call in self.calls]

    def writes(self) -> list[HostCall]:
        """The calls that write, in order."""
        return [call for call in self.calls if call.method in WRITE_METHODS]

    @property
    def participants(self) -> Participants:
        """The operator in both roles, or an app and the pull request's author."""
        if self.writes_as_app:
            return Participants(
                self.operator.host,
                self.operator.login,
                self.pull_request.author_login,
                writer_is_app=True,
            )
        return Participants.for_one_person(self.operator)

    def identify_operator(self, host: str) -> Operator:
        return self._call(HostMethod.IDENTIFY_OPERATOR, (host,), lambda: self.operator)

    def list_open_pull_requests(self, host: str) -> list[str]:
        def listed() -> list[str]:
            own = self.pull_request
            is_listed = own.ref.host == host and own.state is PullRequestState.OPEN
            return [own.url] if is_listed else []

        return self._call(HostMethod.LIST_OPEN_PULL_REQUESTS, (host,), listed)

    def list_pull_requests(
        self,
        host: str,
        owner: str,
        name: str,
        author_login: str | None,
        opened_since: date | None = None,
    ) -> list[ListedPullRequest]:
        def listed() -> list[ListedPullRequest]:
            return list(listing_of(self.pull_request, host, owner, name, author_login))

        return self._call(
            HostMethod.LIST_PULL_REQUESTS,
            listing_arguments(host, owner, name, author_login, opened_since),
            listed,
        )

    def read_repository_pull_requests(
        self, host: str, owner: str, name: str, settings_path: str
    ) -> RepositoryPullRequests:
        return self._call(
            HostMethod.READ_REPOSITORY_PULL_REQUESTS,
            (host, owner, name, settings_path),
            lambda: RepositoryPullRequests(
                self.settings_text, tuple(open_listing_of(self.pull_request))
            ),
        )

    def read_settings_file(
        self, host: str, owner: str, name: str, settings_path: str
    ) -> str | None:
        return self._call(
            HostMethod.READ_SETTINGS_FILE,
            (host, owner, name, settings_path),
            lambda: self.settings_text,
        )

    def read_pull_request(self, ref: PullRequestRef) -> PullRequest:
        return self._call(HostMethod.READ_PULL_REQUEST, (), lambda: self.pull_request)

    def read_review_threads(self, ref: PullRequestRef) -> list[ReviewThread]:
        return self._call(
            HostMethod.READ_REVIEW_THREADS, (), lambda: list(self.threads)
        )

    def read_comments(self, ref: PullRequestRef) -> list[PullRequestComment]:
        return self._call(HostMethod.READ_COMMENTS, (), lambda: list(self.comments))

    def read_reviews(self, ref: PullRequestRef) -> list[SubmittedReview]:
        return self._call(HostMethod.READ_REVIEWS, (), lambda: list(self.reviews))

    def read_branch_head(self, ref: PullRequestRef, branch: str) -> str | None:
        return self._call(
            HostMethod.READ_BRANCH_HEAD, (branch,), lambda: self._head_of(branch)
        )

    def read_merge_readiness(self, ref: PullRequestRef) -> MergeReadiness:
        def read() -> MergeReadiness:
            if self.readiness is None:
                raise AssertionError("no readiness set")
            return self.readiness

        return self._call(HostMethod.READ_MERGE_READINESS, (), read)

    def pushes_bring_review(self, pull_request: PullRequest) -> bool:
        return self._call(
            HostMethod.PUSHES_BRING_REVIEW, (), lambda: self.brings_review
        )

    def check_can_request_copilot(self) -> None:
        self._call(HostMethod.CHECK_CAN_REQUEST_COPILOT, (), lambda: None)

    def reply_to_thread(self, ref: PullRequestRef, thread_id: str, body: str) -> None:
        def apply() -> None:
            index, thread = self._thread(thread_id)
            number = len(thread.comments) + 1
            url = f"{self.pull_request.url}#reply-{thread_id}-{number}"
            reply = ThreadComment(
                self.operator.login, body, CREATED_AT, url, self.writes_as_app
            )
            self.threads[index] = replace(thread, comments=(*thread.comments, reply))

        self._call(HostMethod.REPLY_TO_THREAD, (thread_id, body), apply)

    def resolve_thread(self, ref: PullRequestRef, thread_id: str) -> None:
        def apply() -> None:
            index, thread = self._thread(thread_id)
            self.threads[index] = replace(thread, is_resolved=True)

        self._call(HostMethod.RESOLVE_THREAD, (thread_id,), apply)

    def create_comment(
        self, ref: PullRequestRef, pull_request_id: str, body: str
    ) -> PullRequestComment:
        def apply() -> PullRequestComment:
            number = len(self.comments) + 1
            comment = PullRequestComment(
                f"IC_{number}",
                self.operator.login,
                body,
                CREATED_AT,
                f"{self.pull_request.url}#issuecomment-{number}",
                self.writes_as_app,
            )
            self.comments.append(comment)
            return comment

        return self._call(HostMethod.CREATE_COMMENT, (pull_request_id, body), apply)

    def update_comment(self, ref: PullRequestRef, comment_id: str, body: str) -> None:
        def apply() -> None:
            ids = [comment.id for comment in self.comments]
            if comment_id not in ids:
                raise AssertionError(f"no comment {comment_id}")
            index = ids.index(comment_id)
            self.comments[index] = replace(self.comments[index], body=body)

        self._call(HostMethod.UPDATE_COMMENT, (comment_id, body), apply)

    def request_review(self, ref: PullRequestRef, reviewer: str) -> None:
        self._call(
            HostMethod.REQUEST_REVIEW,
            (reviewer,),
            lambda: self.review_requests.append(reviewer),
        )

    def merge(self, ref: PullRequestRef, method: MergeMethod, head_sha: str) -> None:
        def apply() -> None:
            if self.merge_applies:
                self.pull_request = replace(
                    self.pull_request, state=PullRequestState.MERGED
                )

        self._call(HostMethod.MERGE, (method, head_sha), apply)

    def _call[T](
        self,
        method: HostMethod,
        arguments: tuple[object, ...],
        apply: Callable[[], T],
    ) -> T:
        call = HostCall(method, arguments)
        return record_call(self.calls, self.failures, call, apply)

    def _thread(self, thread_id: str) -> tuple[int, ReviewThread]:
        for index, thread in enumerate(self.threads):
            if thread.id == thread_id:
                return index, thread
        raise AssertionError(f"no thread {thread_id}")

    def _head_of(self, branch: str) -> str | None:
        if branch in self.branch_heads:
            return self.branch_heads[branch]
        if self.origin is None or self.git_env is None:
            raise AssertionError(f"no head set for {branch} and no origin")
        listed = git(
            self.origin,
            "for-each-ref",
            "--format=%(refname) %(objectname)",
            "refs/heads",
            env=dict(self.git_env),
        )
        heads = dict(line.split(" ") for line in listed.splitlines())
        return heads.get(f"refs/heads/{branch}")
