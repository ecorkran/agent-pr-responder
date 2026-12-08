"""The review a round answers (slice 102 design, D6)."""

import json
from datetime import UTC, datetime

from agent_review.host.github import PAGE_SIZE, GitHubHost
from agent_review.host.port import SubmittedReview
from agent_review.round.answered_review import answered_review
from tests.support.gh import REF, result, reviews_argv
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner

ALLOWED = ["reviewer"]


def submitted(review_id: str, login: str | None, hour: int) -> SubmittedReview:
    return SubmittedReview(review_id, login, datetime(2026, 11, 22, hour, tzinfo=UTC))


def test_latest_review_by_an_allowed_reviewer() -> None:
    reviews = [
        submitted("late", "reviewer", 12),
        submitted("early", "reviewer", 9),
        submitted("stranger", "someone-else", 15),
    ]
    assert answered_review(reviews, ALLOWED) == reviews[0]


def test_login_case_is_ignored() -> None:
    reviews = [submitted("one", "ReViewer", 9)]
    assert answered_review(reviews, ALLOWED) == reviews[0]


def test_review_with_no_author_is_never_answered() -> None:
    reviews = [submitted("old", "reviewer", 9), submitted("ghost", None, 15)]
    assert answered_review(reviews, ALLOWED) == reviews[0]


def test_none_when_no_allowed_reviewer_reviewed() -> None:
    assert answered_review([submitted("one", "other", 9)], ALLOWED) is None
    assert answered_review([], ALLOWED) is None


def test_pending_review_read_from_the_host_is_not_answered() -> None:
    author = {"login": "reviewer"}
    nodes = [
        {"id": "done", "author": author, "submittedAt": "2026-11-22T09:00:00Z"},
        {"id": "pending", "author": author, "submittedAt": None},
    ]
    connection = {"pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": nodes}
    pull_request = {"reviews": connection}
    stdout = json.dumps({"data": {"repository": {"pullRequest": pull_request}}})
    call = ExpectedCall(reviews_argv(PAGE_SIZE), result(stdout))
    host = GitHubHost(ReplayingCommandRunner([call]), PAGE_SIZE)
    answered = answered_review(host.read_reviews(REF), ALLOWED)
    assert answered is not None and answered.id == "done"
