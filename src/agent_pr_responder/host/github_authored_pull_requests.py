"""The read of a repository's pull requests, one author's or all (slice 104, D8)."""

from __future__ import annotations

from datetime import date

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.gh_calls import (
    build_argv,
    checked_pull_request_url,
    read_call,
    read_pages,
)
from agent_pr_responder.host.gh_runner import GhRunner
from agent_pr_responder.host.github_queries import AUTHORED_PULL_REQUESTS_QUERY
from agent_pr_responder.host.github_responses import (
    AuthoredPullRequestNode,
    AuthoredPullRequestsResponse,
    SearchConnection,
)
from agent_pr_responder.host.port import ListedPullRequest

AUTHORED_PULL_REQUESTS_READ = "authored pull requests"


def read_authored_pull_requests(
    gh: GhRunner,
    page_size: int,
    host: str,
    owner: str,
    name: str,
    author_login: str | None,
    opened_since: date | None = None,
) -> list[ListedPullRequest]:
    """Return every pull request `author_login` opened in `owner/name`, any state.

    Without an author, everybody's; with a day, those opened on it or later.

    Raises:
        HostError: a page cannot be read, a URL names no pull request, or the
            search matched more pull requests than were read (a part is never
            counted as the whole).
    """
    search_query = f"repo:{owner}/{name} is:pr"
    if author_login is not None:
        search_query += f" author:{author_login}"
    if opened_since is not None:
        search_query += f" created:>={opened_since.isoformat()}"
    matched: list[int] = []

    def fetch(cursor: str | None) -> SearchConnection[AuthoredPullRequestNode]:
        fields = {"searchQuery": search_query}
        if cursor is not None:
            fields["cursor"] = cursor
        argv = build_argv(
            host, AUTHORED_PULL_REQUESTS_QUERY, fields, {"pageSize": page_size}
        )
        response = read_call(
            gh, argv, AUTHORED_PULL_REQUESTS_READ, AuthoredPullRequestsResponse
        )
        if response.data is None:
            raise HostError(f"{AUTHORED_PULL_REQUESTS_READ}: response has no data")
        if not matched:
            matched.append(response.data.search.issueCount)
        return response.data.search

    nodes = read_pages(fetch, AUTHORED_PULL_REQUESTS_READ)
    if matched[0] > len(nodes):
        raise HostError(
            f"{AUTHORED_PULL_REQUESTS_READ}: the search matched {matched[0]} pull "
            f"requests in {owner}/{name} but {len(nodes)} were read"
        )
    return [
        ListedPullRequest(
            checked_pull_request_url(node.url, AUTHORED_PULL_REQUESTS_READ),
            node.state,
        )
        for node in nodes
    ]
