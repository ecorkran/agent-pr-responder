"""Load test of paged reads: MAX_PAGES full pages parsed and joined in bound.

Scope: decoding and validating 1,000 threads through the replaying runner. The
subprocess layer is covered by tests/test_process.py, not here.
"""

import time

from agent_pr_responder.host.gh_calls import MAX_PAGES
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from tests.support.gh import REF, result, threads_argv
from tests.support.pages import thread_node, threads_page
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner

TIME_BOUND_SECONDS = 2.0


def full_pages() -> list[ExpectedCall]:
    calls: list[ExpectedCall] = []
    for page in range(MAX_PAGES):
        nodes = [thread_node(page * PAGE_SIZE + i) for i in range(PAGE_SIZE)]
        last = page == MAX_PAGES - 1
        cursor_in = None if page == 0 else f"c{page}"
        stdout = threads_page(nodes, not last, None if last else f"c{page + 1}")
        calls.append(ExpectedCall(threads_argv(PAGE_SIZE, cursor_in), result(stdout)))
    return calls


def test_max_pages_of_threads_within_bound() -> None:
    runner = ReplayingCommandRunner(full_pages())
    started = time.perf_counter()
    threads = GitHubHost(runner, PAGE_SIZE).read_review_threads(REF)
    elapsed = time.perf_counter() - started
    assert len(runner.calls) == MAX_PAGES
    assert len(threads) == MAX_PAGES * PAGE_SIZE
    assert elapsed < TIME_BOUND_SECONDS, f"read took {elapsed:.2f}s"
