import json

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.gh_calls import MAX_PAGES
from agent_pr_responder.host.github import GitHubHost
from tests.support.gh import REF, result, threads_argv
from tests.support.pages import thread_node, threads_page
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)

RECORDED_PAGE_SIZE = 4


def test_recorded_pages_are_joined_in_order() -> None:
    first = load_fixture("threads-page-1.json")
    cursor = json.loads(first)["data"]["repository"]["pullRequest"]["reviewThreads"][
        "pageInfo"
    ]["endCursor"]
    runner = ReplayingCommandRunner(
        [
            ExpectedCall(threads_argv(RECORDED_PAGE_SIZE), result(first)),
            ExpectedCall(
                threads_argv(RECORDED_PAGE_SIZE, cursor),
                result(load_fixture("threads-page-2.json")),
            ),
        ]
    )
    threads = GitHubHost(runner, RECORDED_PAGE_SIZE).read_review_threads(REF)
    expected = json.loads(load_fixture("threads.json"))["data"]["repository"][
        "pullRequest"
    ]["reviewThreads"]["nodes"]
    assert [thread.id for thread in threads] == [node["id"] for node in expected]
    runner.assert_all_called()


def test_page_beyond_bound_fails() -> None:
    # Generated pages: every page, including the tenth, reports a further page.
    calls = [
        ExpectedCall(
            threads_argv(1, None if n == 0 else f"c{n}"),
            result(threads_page([thread_node(n)], True, f"c{n + 1}")),
        )
        for n in range(MAX_PAGES)
    ]
    runner = ReplayingCommandRunner(calls)
    with pytest.raises(HostError, match=f"review threads: more than {MAX_PAGES}"):
        GitHubHost(runner, 1).read_review_threads(REF)
    runner.assert_all_called()


def test_further_page_without_cursor_fails() -> None:
    # Generated page: hasNextPage true with a null endCursor.
    runner = ReplayingCommandRunner(
        [ExpectedCall(threads_argv(1), result(threads_page([], True, None)))]
    )
    with pytest.raises(HostError, match="review threads: page 1 .* no cursor"):
        GitHubHost(runner, 1).read_review_threads(REF)
