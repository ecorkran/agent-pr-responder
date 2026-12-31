"""Generated list pages, for paging tests."""

from __future__ import annotations

import json


def thread_node(index: int) -> dict[str, object]:
    """Return one generated, unresolved thread node."""
    return {
        "id": f"PRRT_{index}",
        "isResolved": False,
        "isOutdated": False,
        "path": f"file_{index}.py",
        "line": index,
        "comments": {
            "pageInfo": {"hasNextPage": False},
            "nodes": [
                {
                    "author": {
                        "__typename": "Bot",
                        "login": "copilot-pull-request-reviewer",
                    },
                    "body": f"comment {index}",
                    "createdAt": "2026-11-22T12:00:00Z",
                    "url": f"https://github.com/cli/cli/pull/15081#discussion_r{index}",
                }
            ],
        },
    }


def threads_page(
    nodes: list[dict[str, object]], has_next: bool, cursor: str | None
) -> str:
    """Return a threads response holding `nodes`."""
    return pull_request_page("reviewThreads", nodes, has_next, cursor)


def pull_request_page(
    connection_name: str,
    nodes: list[dict[str, object]],
    has_next: bool = False,
    cursor: str | None = None,
) -> str:
    """Return one page of one of a pull request's lists, holding `nodes`."""
    connection = {
        "pageInfo": {"hasNextPage": has_next, "endCursor": cursor},
        "nodes": nodes,
    }
    data = {"repository": {"pullRequest": {connection_name: connection}}}
    return json.dumps({"data": data})


def authored_pull_requests_page(
    states_by_url: dict[str, str],
    issue_count: int,
    has_next: bool = False,
    cursor: str | None = None,
) -> str:
    """Return an authored pull requests response: one node for each URL and state."""
    connection = {
        "issueCount": issue_count,
        "pageInfo": {"hasNextPage": has_next, "endCursor": cursor},
        "nodes": [{"url": url, "state": state} for url, state in states_by_url.items()],
    }
    return json.dumps({"data": {"search": connection}})


def open_pull_requests_page(
    urls: list[str], has_next: bool = False, cursor: str | None = None
) -> str:
    """Return an open pull requests response listing `urls`."""
    connection = {
        "pageInfo": {"hasNextPage": has_next, "endCursor": cursor},
        "nodes": [{"url": url} for url in urls],
    }
    return json.dumps({"data": {"viewer": {"pullRequests": connection}}})
