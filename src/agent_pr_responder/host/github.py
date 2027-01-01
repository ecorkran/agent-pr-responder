"""GitHubHost: the host port over `gh`."""

from __future__ import annotations

import logging
from collections.abc import Mapping
from datetime import date

from pydantic import BaseModel

from agent_pr_responder.errors import HostError, HostWriteError
from agent_pr_responder.host import (
    github_mapping,
    github_merge,
    github_mutations,
    github_queries,
    github_repository_pull_requests,
    github_rules,
)
from agent_pr_responder.host.call_kind import WRITE_CALL
from agent_pr_responder.host.credentials import PROCESS_CREDENTIALS, HostCredentials
from agent_pr_responder.host.gh_calls import (
    build_argv,
    exit_error,
    pull_request_of,
    read_call,
    read_pages,
    read_response,
)
from agent_pr_responder.host.gh_runner import GhRunner
from agent_pr_responder.host.gh_version import check_gh_version
from agent_pr_responder.host.github_authored_pull_requests import (
    read_authored_pull_requests,
)
from agent_pr_responder.host.github_open_pull_requests import read_open_pull_requests
from agent_pr_responder.host.github_responses import (
    AddCommentResponse,
    BranchHeadResponse,
    CommentNode,
    CommentsResponse,
    Connection,
    PullRequestResponse,
    ReplyResponse,
    ResolveThreadResponse,
    ReviewNode,
    ReviewRequestsResponse,
    ReviewsResponse,
    ThreadNode,
    ThreadsResponse,
    UpdateCommentResponse,
    ViewerResponse,
)
from agent_pr_responder.host.port import (
    ListedPullRequest,
    MergeMethod,
    MergeReadiness,
    Operator,
    PullRequest,
    PullRequestComment,
    RepositoryPullRequests,
    ReviewThread,
    SubmittedReview,
)
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.target import PullRequestRef

logger = logging.getLogger(__name__)

PAGE_SIZE = 100

VIEWER_READ = "viewer"
PULL_REQUEST_READ = "pull request"
REVIEW_THREADS_READ = "review threads"
COMMENTS_READ = "comments"
REVIEWS_READ = "reviews"
BRANCH_HEAD_READ = "branch head"
REVIEW_REQUESTS_READ = "review requests"
BRANCH_REF_PREFIX = "refs/heads/"

REPLY_WRITE = "the reply to thread"
RESOLVE_WRITE = "the resolve of thread"
NEW_COMMENT_WRITE = "a new comment on pull request"
UPDATE_COMMENT_WRITE = "the update of comment"
REVIEW_REQUEST_WRITE = "the review request"


class GitHubHost:
    """The one `HostPort` implementation, reading and writing GitHub through `gh`."""

    def __init__(
        self,
        runner: CommandRunner,
        page_size: int,
        credentials: HostCredentials = PROCESS_CREDENTIALS,
    ) -> None:
        """Run `gh` through `runner`, reading lists `page_size` nodes at a time.

        Every call is signed in by `credentials`, by default the process's own.
        """
        self._gh = GhRunner(runner, credentials)
        self._page_size = page_size

    def identify_operator(self, host: str) -> Operator:
        """Return the login signed in to `host`."""
        argv = build_argv(host, github_queries.VIEWER_QUERY, {}, {})
        response = self._call(argv, VIEWER_READ, ViewerResponse)
        if response.data is None:
            raise HostError(f"{VIEWER_READ}: response has no data")
        return github_mapping.to_operator(host, response.data.viewer.login)

    def list_open_pull_requests(self, host: str) -> list[str]:
        """Return the URLs of the operator's open pull requests on `host`."""
        return read_open_pull_requests(self._gh, self._page_size, host)

    def list_pull_requests(
        self,
        host: str,
        owner: str,
        name: str,
        author_login: str | None,
        opened_since: date | None = None,
    ) -> list[ListedPullRequest]:
        """Return every pull request opened in `owner/name` by an author or anyone."""
        return read_authored_pull_requests(
            self._gh, self._page_size, host, owner, name, author_login, opened_since
        )

    def read_repository_pull_requests(
        self, host: str, owner: str, name: str, settings_path: str
    ) -> RepositoryPullRequests:
        """Return the open pull requests of `owner/name` and its settings file."""
        return github_repository_pull_requests.read_repository_pull_requests(
            self._gh, self._page_size, host, owner, name, settings_path
        )

    def read_settings_file(
        self, host: str, owner: str, name: str, settings_path: str
    ) -> str | None:
        """Return the settings file of the default branch, or None without one."""
        return github_repository_pull_requests.read_settings_file(
            self._gh, host, owner, name, settings_path
        )

    def read_pull_request(self, ref: PullRequestRef) -> PullRequest:
        """Return the pull request `ref` names."""
        argv = build_argv(
            ref.host,
            github_queries.PULL_REQUEST_QUERY,
            {"owner": ref.owner, "name": ref.repository},
            {"number": ref.number},
        )
        response = self._call(argv, PULL_REQUEST_READ, PullRequestResponse)
        node = pull_request_of(response.data, PULL_REQUEST_READ, ref)
        return github_mapping.to_pull_request(ref, node)

    def read_review_threads(self, ref: PullRequestRef) -> list[ReviewThread]:
        """Return every review thread of the pull request."""

        def fetch(cursor: str | None) -> Connection[ThreadNode]:
            argv = self._list_argv(ref, github_queries.REVIEW_THREADS_QUERY, cursor)
            response = self._call(argv, REVIEW_THREADS_READ, ThreadsResponse)
            return pull_request_of(
                response.data, REVIEW_THREADS_READ, ref
            ).reviewThreads

        nodes = read_pages(fetch, REVIEW_THREADS_READ)
        return [github_mapping.to_review_thread(node) for node in nodes]

    def read_comments(self, ref: PullRequestRef) -> list[PullRequestComment]:
        """Return every top-level comment of the pull request."""

        def fetch(cursor: str | None) -> Connection[CommentNode]:
            argv = self._list_argv(ref, github_queries.COMMENTS_QUERY, cursor)
            response = self._call(argv, COMMENTS_READ, CommentsResponse)
            return pull_request_of(response.data, COMMENTS_READ, ref).comments

        nodes = read_pages(fetch, COMMENTS_READ)
        return [github_mapping.to_pull_request_comment(node) for node in nodes]

    def read_reviews(self, ref: PullRequestRef) -> list[SubmittedReview]:
        """Return every submitted review of the pull request."""

        def fetch(cursor: str | None) -> Connection[ReviewNode]:
            argv = self._list_argv(ref, github_queries.REVIEWS_QUERY, cursor)
            response = self._call(argv, REVIEWS_READ, ReviewsResponse)
            return pull_request_of(response.data, REVIEWS_READ, ref).reviews

        nodes = read_pages(fetch, REVIEWS_READ)
        return github_mapping.to_submitted_reviews(nodes)

    def read_branch_head(self, ref: PullRequestRef, branch: str) -> str | None:
        """Return the commit `branch` points at, or None when there is no branch."""
        argv = build_argv(
            ref.host,
            github_queries.BRANCH_HEAD_QUERY,
            {
                "owner": ref.owner,
                "name": ref.repository,
                "qualifiedName": f"{BRANCH_REF_PREFIX}{branch}",
            },
            {},
        )
        response = self._call(argv, BRANCH_HEAD_READ, BranchHeadResponse)
        if response.data is None or response.data.repository is None:
            raise HostError(
                f"{BRANCH_HEAD_READ}: no repository "
                f"{ref.owner}/{ref.repository} on {ref.host}"
            )
        branch_ref = response.data.repository.ref
        return None if branch_ref is None else branch_ref.target.oid

    def reply_to_thread(self, ref: PullRequestRef, thread_id: str, body: str) -> None:
        """Post `body` as a reply on the review thread."""
        self._mutate(
            ref,
            github_mutations.REPLY_TO_THREAD_MUTATION,
            {"threadId": thread_id, "body": body},
            f"{REPLY_WRITE} {thread_id}",
            ReplyResponse,
        )

    def resolve_thread(self, ref: PullRequestRef, thread_id: str) -> None:
        """Mark the review thread resolved."""
        self._mutate(
            ref,
            github_mutations.RESOLVE_THREAD_MUTATION,
            {"threadId": thread_id},
            f"{RESOLVE_WRITE} {thread_id}",
            ResolveThreadResponse,
        )

    def create_comment(
        self, ref: PullRequestRef, pull_request_id: str, body: str
    ) -> PullRequestComment:
        """Post a top-level comment and return it."""
        name = f"{NEW_COMMENT_WRITE} {pull_request_id}"
        data = self._mutate(
            ref,
            github_mutations.ADD_COMMENT_MUTATION,
            {"subjectId": pull_request_id, "body": body},
            name,
            AddCommentResponse,
        ).data
        if data is None:
            raise HostWriteError(f"writing {name}: response has no data")
        node = data.addComment.commentEdge.node
        return github_mapping.to_pull_request_comment(node)

    def update_comment(self, ref: PullRequestRef, comment_id: str, body: str) -> None:
        """Replace the body of a top-level comment."""
        self._mutate(
            ref,
            github_mutations.UPDATE_COMMENT_MUTATION,
            {"id": comment_id, "body": body},
            f"{UPDATE_COMMENT_WRITE} {comment_id}",
            UpdateCommentResponse,
        )

    def request_review(self, ref: PullRequestRef, reviewer: str) -> None:
        """Ask `reviewer` to review the pull request, again if they already did.

        `gh pr edit` exits 0 even when GitHub drops the request, so a new
        review-request event on the timeline is what confirms it.
        """
        repository = f"{ref.host}/{ref.owner}/{ref.repository}"
        argv = ["gh", "pr", "edit", str(ref.number), "--repo", repository]
        argv += ["--add-reviewer", reviewer]
        name = f"{REVIEW_REQUEST_WRITE} to {reviewer} on {repository}#{ref.number}"
        before = self._latest_review_request(ref)
        result = self._gh.run(argv)
        if result.returncode != 0:
            raise exit_error(result, name, WRITE_CALL)
        after = self._latest_review_request(ref)
        if after is None or after == before:
            raise HostWriteError(
                f"writing {name}: gh reported success, but GitHub recorded no "
                "review request"
            )
        logger.info("wrote %s", name)

    def _latest_review_request(self, ref: PullRequestRef) -> str | None:
        """The id of the pull request's newest review-request event, if any."""
        argv = build_argv(
            ref.host,
            github_queries.LATEST_REVIEW_REQUEST_QUERY,
            {"owner": ref.owner, "name": ref.repository},
            {"number": ref.number},
        )
        response = self._call(argv, REVIEW_REQUESTS_READ, ReviewRequestsResponse)
        pull = pull_request_of(response.data, REVIEW_REQUESTS_READ, ref)
        nodes = pull.timelineItems.nodes
        return nodes[-1].id if nodes else None

    def _mutate[ResponseT: BaseModel](
        self,
        ref: PullRequestRef,
        mutation: str,
        fields: Mapping[str, str],
        name: str,
        model: type[ResponseT],
    ) -> ResponseT:
        """Run one mutation, check its response, and log it."""
        argv = build_argv(ref.host, mutation, fields, {})
        result = self._gh.run(argv)
        response = read_response(result, name, model, WRITE_CALL)
        logger.info("wrote %s", name)
        return response

    def read_merge_readiness(self, ref: PullRequestRef) -> MergeReadiness:
        """Return the merge state and check state of the pull request's head."""
        return github_merge.read_merge_readiness(self._gh, ref)

    def merge(self, ref: PullRequestRef, method: MergeMethod, head_sha: str) -> None:
        """Merge the pull request with `method`, only if its head is `head_sha`."""
        github_merge.merge(self._gh, ref, method, head_sha)

    def pushes_bring_review(self, pull_request: PullRequest) -> bool:
        """Whether a rule of the base branch has each push reviewed."""
        ref = pull_request.ref
        path = github_rules.rules_path(ref, pull_request.base_ref)
        argv = github_rules.build_rest_argv(ref.host, path)
        result = self._gh.run(argv)
        rules = github_rules.read_rules_response(result)
        return github_rules.copilot_reviews_pushes(rules, pull_request.is_draft)

    def check_can_request_copilot(self) -> None:
        """Raise when the installed `gh` is too old to ask Copilot for a review."""
        check_gh_version(self._gh)

    def _list_argv(
        self, ref: PullRequestRef, query: str, cursor: str | None
    ) -> list[str]:
        """Build the argv for one page of a list read."""
        fields = {"owner": ref.owner, "name": ref.repository}
        if cursor is not None:
            fields["cursor"] = cursor
        typed = {"number": ref.number, "pageSize": self._page_size}
        return build_argv(ref.host, query, fields, typed)

    def _call[ResponseT: BaseModel](
        self, argv: list[str], read_name: str, model: type[ResponseT]
    ) -> ResponseT:
        """Run one `gh` call and read its response."""
        return read_call(self._gh, argv, read_name, model)
