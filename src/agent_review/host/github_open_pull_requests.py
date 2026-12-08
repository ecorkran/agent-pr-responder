"""The read of the operator's open pull requests on one host (slice 103 D1)."""

from __future__ import annotations

from agent_review.errors import HostError
from agent_review.host.gh_calls import (
    build_argv,
    checked_pull_request_url,
    read_call,
    read_pages,
)
from agent_review.host.github_queries import OPEN_PULL_REQUESTS_QUERY
from agent_review.host.github_responses import (
    Connection,
    OpenPullRequestNode,
    OpenPullRequestsResponse,
)
from agent_review.process import CommandRunner

OPEN_PULL_REQUESTS_READ = "open pull requests"


def read_open_pull_requests(
    runner: CommandRunner, page_size: int, host: str
) -> list[str]:
    """Return the URLs of the signed-in user's open pull requests, as listed.

    Raises:
        HostError: a page cannot be read, or a URL names no pull request.
    """

    def fetch(cursor: str | None) -> Connection[OpenPullRequestNode]:
        fields = {} if cursor is None else {"cursor": cursor}
        typed = {"pageSize": page_size}
        argv = build_argv(host, OPEN_PULL_REQUESTS_QUERY, fields, typed)
        response = read_call(
            runner, argv, OPEN_PULL_REQUESTS_READ, OpenPullRequestsResponse
        )
        if response.data is None:
            raise HostError(f"{OPEN_PULL_REQUESTS_READ}: response has no data")
        return response.data.viewer.pullRequests

    nodes = read_pages(fetch, OPEN_PULL_REQUESTS_READ)
    return [
        checked_pull_request_url(node.url, OPEN_PULL_REQUESTS_READ) for node in nodes
    ]
