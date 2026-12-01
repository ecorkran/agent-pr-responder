"""The read of the operator's open pull requests on one host (slice 103 D1)."""

from __future__ import annotations

import logging

from review_agent.errors import HostError, TargetError
from review_agent.host.gh_calls import build_argv, read_call, read_pages
from review_agent.host.github_queries import OPEN_PULL_REQUESTS_QUERY
from review_agent.host.github_responses import (
    Connection,
    OpenPullRequestNode,
    OpenPullRequestsResponse,
)
from review_agent.process import CommandRunner
from review_agent.target import parse_pull_request_url

logger = logging.getLogger(__name__)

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
    return [_checked_url(node.url) for node in nodes]


def _checked_url(url: str) -> str:
    try:
        parse_pull_request_url(url)
    except TargetError as error:
        logger.exception("%s: cannot use %r", OPEN_PULL_REQUESTS_READ, url)
        raise HostError(f"{OPEN_PULL_REQUESTS_READ}: {error}") from error
    return url
