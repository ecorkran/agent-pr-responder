"""Load test of the listing read: MAX_PAGES full pages parsed and checked in bound.

Scope: decoding, validating and checking 1,000 URLs through the replaying
runner. The subprocess layer is covered by tests/test_process.py, not here.
"""

import time

from agent_pr_responder.host.gh_calls import MAX_PAGES
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from tests.support.gh import open_pull_requests_argv, result
from tests.support.pages import open_pull_requests_page
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner

TIME_BOUND_SECONDS = 2.0


def full_pages() -> list[ExpectedCall]:
    calls: list[ExpectedCall] = []
    for page in range(MAX_PAGES):
        urls = [
            f"https://github.com/owner/name/pull/{page * PAGE_SIZE + i + 1}"
            for i in range(PAGE_SIZE)
        ]
        last = page == MAX_PAGES - 1
        cursor_in = None if page == 0 else f"c{page}"
        stdout = open_pull_requests_page(
            urls, not last, None if last else f"c{page + 1}"
        )
        argv = open_pull_requests_argv(PAGE_SIZE, cursor_in)
        calls.append(ExpectedCall(argv, result(stdout)))
    return calls


def test_max_pages_of_open_pull_requests_within_bound() -> None:
    runner = ReplayingCommandRunner(full_pages())
    started = time.perf_counter()
    urls = GitHubHost(runner, PAGE_SIZE).list_open_pull_requests("github.com")
    elapsed = time.perf_counter() - started
    assert len(runner.calls) == MAX_PAGES
    assert len(urls) == MAX_PAGES * PAGE_SIZE
    assert elapsed < TIME_BOUND_SECONDS, f"read took {elapsed:.2f}s"
