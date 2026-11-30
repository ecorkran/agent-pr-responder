"""GitHubHost: the host port over `gh api graphql`."""

from __future__ import annotations

import json
import logging
import os
from collections.abc import Callable, Mapping
from typing import Any

from pydantic import BaseModel, ValidationError

from review_agent.errors import HostError
from review_agent.host import github_mapping, github_queries
from review_agent.host.github_responses import (
    BranchHeadResponse,
    CommentNode,
    CommentsResponse,
    Connection,
    GraphQLResponse,
    PullRequestResponse,
    RepositoryData,
    ReviewNode,
    ReviewsResponse,
    ThreadNode,
    ThreadsResponse,
    ViewerResponse,
)
from review_agent.host.port import (
    Operator,
    PullRequest,
    PullRequestComment,
    ReviewThread,
    SubmittedReview,
)
from review_agent.process import GH_ENV_OVERRIDES, CommandResult, CommandRunner
from review_agent.target import PullRequestRef
from review_agent.validation_message import describe_validation_error

logger = logging.getLogger(__name__)

PAGE_SIZE = 100
MAX_PAGES = 10
GH_TIMEOUT_SECONDS = 60

VIEWER_READ = "viewer"
PULL_REQUEST_READ = "pull request"
REVIEW_THREADS_READ = "review threads"
COMMENTS_READ = "comments"
REVIEWS_READ = "reviews"
BRANCH_HEAD_READ = "branch head"
BRANCH_REF_PREFIX = "refs/heads/"


class GitHubHost:
    """The one `HostPort` implementation, reading GitHub through `gh`."""

    def __init__(self, runner: CommandRunner, page_size: int) -> None:
        """Run `gh` through `runner`, reading lists `page_size` nodes at a time."""
        self._runner = runner
        self._page_size = page_size

    def identify_operator(self, host: str) -> Operator:
        """Return the login signed in to `host`."""
        argv = build_argv(host, github_queries.VIEWER_QUERY, {}, {})
        response = self._call(argv, VIEWER_READ, ViewerResponse)
        if response.data is None:
            raise HostError(f"{VIEWER_READ}: response has no data")
        return github_mapping.to_operator(host, response.data.viewer.login)

    def read_pull_request(self, ref: PullRequestRef) -> PullRequest:
        """Return the pull request `ref` names."""
        argv = build_argv(
            ref.host,
            github_queries.PULL_REQUEST_QUERY,
            {"owner": ref.owner, "name": ref.repository},
            {"number": ref.number},
        )
        response = self._call(argv, PULL_REQUEST_READ, PullRequestResponse)
        node = _pull_request_of(response.data, PULL_REQUEST_READ, ref)
        return github_mapping.to_pull_request(ref, node)

    def read_review_threads(self, ref: PullRequestRef) -> list[ReviewThread]:
        """Return every review thread of the pull request."""

        def fetch(cursor: str | None) -> Connection[ThreadNode]:
            argv = self._list_argv(ref, github_queries.REVIEW_THREADS_QUERY, cursor)
            response = self._call(argv, REVIEW_THREADS_READ, ThreadsResponse)
            return _pull_request_of(
                response.data, REVIEW_THREADS_READ, ref
            ).reviewThreads

        nodes = read_pages(fetch, REVIEW_THREADS_READ)
        return [github_mapping.to_review_thread(node) for node in nodes]

    def read_comments(self, ref: PullRequestRef) -> list[PullRequestComment]:
        """Return every top-level comment of the pull request."""

        def fetch(cursor: str | None) -> Connection[CommentNode]:
            argv = self._list_argv(ref, github_queries.COMMENTS_QUERY, cursor)
            response = self._call(argv, COMMENTS_READ, CommentsResponse)
            return _pull_request_of(response.data, COMMENTS_READ, ref).comments

        nodes = read_pages(fetch, COMMENTS_READ)
        return [github_mapping.to_pull_request_comment(node) for node in nodes]

    def read_reviews(self, ref: PullRequestRef) -> list[SubmittedReview]:
        """Return every submitted review of the pull request."""

        def fetch(cursor: str | None) -> Connection[ReviewNode]:
            argv = self._list_argv(ref, github_queries.REVIEWS_QUERY, cursor)
            response = self._call(argv, REVIEWS_READ, ReviewsResponse)
            return _pull_request_of(response.data, REVIEWS_READ, ref).reviews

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
        result = self._runner.run(argv, timeout=GH_TIMEOUT_SECONDS, env=gh_env())
        return read_response(result, read_name, model)


def build_argv(
    host: str, query: str, fields: Mapping[str, str], typed: Mapping[str, int]
) -> list[str]:
    """Return the `gh api graphql` argv: `-f` for strings, `-F` for integers."""
    argv = ["gh", "api", "graphql", f"--hostname={host}", "-f", f"query={query}"]
    for name, value in fields.items():
        argv += ["-f", f"{name}={value}"]
    for name, number in typed.items():
        argv += ["-F", f"{name}={number}"]
    return argv


def gh_env() -> dict[str, str]:
    """Return the parent's environment with prompts, banners and colour off."""
    return {**os.environ, **GH_ENV_OVERRIDES}


def read_response[ResponseT: BaseModel](
    result: CommandResult, read_name: str, model: type[ResponseT]
) -> ResponseT:
    """Check a `gh` result and validate it against `model`.

    In order: stdout must parse as JSON (else the exit code or the decoder's
    message is reported); a non-empty `errors` array fails whatever the exit
    code; a non-zero exit fails with `gh`'s stderr; then `model` validates.
    """
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        if result.returncode != 0:
            logger.exception("%s: gh exited %s", read_name, result.returncode)
            raise _exit_error(result, read_name) from error
        logger.exception("%s: response is not JSON", read_name)
        raise HostError(f"{read_name}: response is not JSON: {error}") from error
    envelope = _validate(GraphQLResponse[Any], payload, read_name)
    if envelope.errors:
        messages = "; ".join(item.message for item in envelope.errors)
        raise HostError(f"{read_name} failed: {messages}")
    if result.returncode != 0:
        raise _exit_error(result, read_name)
    return _validate(model, payload, read_name)


def read_pages[NodeT](
    fetch_page: Callable[[str | None], Connection[NodeT]], read_name: str
) -> list[NodeT]:
    """Read every page of a list, at most `MAX_PAGES`, joining nodes in order."""
    nodes: list[NodeT] = []
    cursor: str | None = None
    for page_number in range(1, MAX_PAGES + 1):
        page = fetch_page(cursor)
        nodes.extend(page.nodes)
        if not page.pageInfo.hasNextPage:
            return nodes
        if page.pageInfo.endCursor is None:
            raise HostError(
                f"{read_name}: page {page_number} reports a further page "
                "but gives no cursor"
            )
        cursor = page.pageInfo.endCursor
    raise HostError(f"{read_name}: more than {MAX_PAGES} pages; stopped at the bound")


def _validate[ModelT: BaseModel](
    model: type[ModelT], payload: object, read_name: str
) -> ModelT:
    """Validate a parsed response, mapping a failure to `HostError`."""
    try:
        return model.model_validate(payload)
    except ValidationError as error:
        logger.exception("%s: response does not match", read_name)
        raise HostError(
            f"{read_name}: response does not match the query: "
            f"{describe_validation_error(error)}"
        ) from error


def _exit_error(result: CommandResult, read_name: str) -> HostError:
    """Return the error for a non-zero `gh` exit."""
    return HostError(
        f"gh failed reading {read_name} (exit {result.returncode}): "
        f"{' '.join(result.stderr.split())}"
    )


def _pull_request_of[PullRequestT](
    data: RepositoryData[PullRequestT] | None, read_name: str, ref: PullRequestRef
) -> PullRequestT:
    """Return the pull request in `data`, or fail naming the read."""
    if data is None or data.repository is None or data.repository.pullRequest is None:
        raise HostError(
            f"{read_name}: no pull request {ref.owner}/{ref.repository}#{ref.number} "
            f"on {ref.host}"
        )
    return data.repository.pullRequest
