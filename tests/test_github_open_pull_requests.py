"""The read of the operator's open pull requests (slice 103 D1)."""

import json

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from tests.support.gh import open_pull_requests_argv, result
from tests.support.pages import open_pull_requests_page
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)

HOST = "github.com"
# The page size the two fixtures were recorded with.
RECORDED_PAGE_SIZE = 2
RECORDED_REPOSITORY = "https://github.com/example-owner/example-repo-1"


def listing(stdout: str, returncode: int = 0, stderr: str = "") -> list[str]:
    """The listing read, answered by one `gh` result."""
    call = ExpectedCall(
        open_pull_requests_argv(PAGE_SIZE), result(stdout, returncode, stderr)
    )
    return GitHubHost(
        ReplayingCommandRunner([call]), PAGE_SIZE
    ).list_open_pull_requests(HOST)


def test_recorded_pages_are_read_and_joined_in_order() -> None:
    first = load_fixture("open-pull-requests-page-1.json")
    cursor = json.loads(first)["data"]["viewer"]["pullRequests"]["pageInfo"][
        "endCursor"
    ]
    runner = ReplayingCommandRunner(
        [
            ExpectedCall(open_pull_requests_argv(RECORDED_PAGE_SIZE), result(first)),
            ExpectedCall(
                open_pull_requests_argv(RECORDED_PAGE_SIZE, cursor),
                result(load_fixture("open-pull-requests-page-2.json")),
            ),
        ]
    )
    urls = GitHubHost(runner, RECORDED_PAGE_SIZE).list_open_pull_requests(HOST)
    assert urls == [f"{RECORDED_REPOSITORY}/pull/{n}" for n in (1, 3, 6, 7)]
    runner.assert_all_called()


def test_argv_names_the_host() -> None:
    argv = open_pull_requests_argv(PAGE_SIZE, host="example.ghe.com")
    runner = ReplayingCommandRunner(
        [ExpectedCall(argv, result(open_pull_requests_page([])))]
    )
    assert (
        GitHubHost(runner, PAGE_SIZE).list_open_pull_requests("example.ghe.com") == []
    )
    runner.assert_all_called()


def test_empty_page_gives_no_urls() -> None:
    assert listing(open_pull_requests_page([])) == []


def test_graphql_errors_name_the_read() -> None:
    body = json.dumps({"errors": [{"message": "something went wrong"}]})
    with pytest.raises(HostError, match="open pull requests.*something went wrong"):
        listing(body)


def test_non_zero_exit_reports_stderr() -> None:
    with pytest.raises(HostError, match="open pull requests.*not logged in"):
        listing("", 1, "gh: not logged in")


def test_response_without_data_fails() -> None:
    with pytest.raises(HostError, match="open pull requests: response has no data"):
        listing(json.dumps({"data": None}))


def test_url_that_names_no_pull_request_fails() -> None:
    url = "https://github.com/example-owner/example-repo-1/issues/4"
    with pytest.raises(HostError, match="open pull requests.*issues/4"):
        listing(open_pull_requests_page([url]))
