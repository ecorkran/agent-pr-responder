"""The read of one author's pull requests in one repository (slice 104 D8)."""

import json

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import ListedPullRequest, PullRequestState
from tests.support.gh import authored_pull_requests_argv, result
from tests.support.pages import authored_pull_requests_page
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)

HOST = "github.com"
OWNER = "example-owner"
NAME = "example-repo-1"
AUTHOR = "operator-login"
# The page size the two fixtures were recorded with.
RECORDED_PAGE_SIZE = 6
BASE = f"https://github.com/{OWNER}/{NAME}/pull"


def listing(
    calls: list[ExpectedCall], page_size: int = PAGE_SIZE
) -> list[ListedPullRequest]:
    runner = ReplayingCommandRunner(calls)
    listed = GitHubHost(runner, page_size).list_pull_requests(HOST, OWNER, NAME, AUTHOR)
    runner.assert_all_called()
    return listed


def one_page(stdout: str, returncode: int = 0, stderr: str = "") -> list[ExpectedCall]:
    argv = authored_pull_requests_argv(PAGE_SIZE)
    return [ExpectedCall(argv, result(stdout, returncode, stderr))]


def test_recorded_pages_are_read_in_order_with_each_state_mapped() -> None:
    first = load_fixture("authored-pull-requests-page-1.json")
    cursor = json.loads(first)["data"]["search"]["pageInfo"]["endCursor"]
    calls = [
        ExpectedCall(authored_pull_requests_argv(RECORDED_PAGE_SIZE), result(first)),
        ExpectedCall(
            authored_pull_requests_argv(RECORDED_PAGE_SIZE, cursor),
            result(load_fixture("authored-pull-requests-page-2.json")),
        ),
    ]
    listed = listing(calls, RECORDED_PAGE_SIZE)
    assert len(listed) == 12
    assert {pull.state for pull in listed} == set(PullRequestState)
    assert listed[0] == ListedPullRequest(f"{BASE}/12", PullRequestState.MERGED)
    assert [pull.url for pull in listed] == [f"{BASE}/{n}" for n in range(12, 0, -1)]


def test_a_search_that_matched_more_than_it_gave_raises() -> None:
    page = authored_pull_requests_page({f"{BASE}/1": "OPEN"}, issue_count=2)
    with pytest.raises(HostError, match="matched 2 pull requests .* 1 were read"):
        listing(one_page(page))


def test_a_complete_search_is_accepted() -> None:
    page = authored_pull_requests_page({f"{BASE}/1": "MERGED"}, issue_count=1)
    assert listing(one_page(page)) == [
        ListedPullRequest(f"{BASE}/1", PullRequestState.MERGED)
    ]


def test_a_graphql_errors_array_raises() -> None:
    body = json.dumps({"errors": [{"message": "search is down"}]})
    with pytest.raises(HostError, match="search is down"):
        listing(one_page(body))


def test_a_non_zero_exit_raises() -> None:
    with pytest.raises(HostError, match=r"exit 1.*rate limited"):
        listing(one_page("", returncode=1, stderr="rate limited"))


def test_a_url_that_names_no_pull_request_raises() -> None:
    page = authored_pull_requests_page({"https://github.com/o/r/issues/1": "OPEN"}, 1)
    with pytest.raises(HostError, match="authored pull requests"):
        listing(one_page(page))
