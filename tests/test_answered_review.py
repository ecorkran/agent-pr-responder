"""The review a round answers (slice 102 design, D6)."""

import json
from dataclasses import replace
from datetime import UTC, datetime

import pytest

from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import SubmittedReview
from agent_pr_responder.participants import Participants
from agent_pr_responder.round import check_unattended_round
from agent_pr_responder.round.answered_review import answered_review
from agent_pr_responder.round_record import (
    SCHEMA_VERSION,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
)
from agent_pr_responder.squadron_marker import pull_request_key
from agent_pr_responder.target import PullRequestRef
from tests.support.gh import REF, result, reviews_argv
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)
from tests.support.run_stage import recorded_round

ALLOWED = ["reviewer"]
PARTICIPANTS = Participants("github.com", "operator-login", "operator-login")


def submitted(review_id: str, login: str | None, hour: int) -> SubmittedReview:
    return SubmittedReview(review_id, login, datetime(2026, 11, 22, hour, tzinfo=UTC))


def test_latest_review_by_an_allowed_reviewer() -> None:
    reviews = [
        submitted("late", "reviewer", 12),
        submitted("early", "reviewer", 9),
        submitted("stranger", "someone-else", 15),
    ]
    assert answered_review(reviews, ALLOWED, PARTICIPANTS, REF) == reviews[0]


def test_login_case_is_ignored() -> None:
    reviews = [submitted("one", "ReViewer", 9)]
    assert answered_review(reviews, ALLOWED, PARTICIPANTS, REF) == reviews[0]


def test_review_with_no_author_is_never_answered() -> None:
    reviews = [submitted("old", "reviewer", 9), submitted("ghost", None, 15)]
    assert answered_review(reviews, ALLOWED, PARTICIPANTS, REF) == reviews[0]


def test_none_when_no_allowed_reviewer_reviewed() -> None:
    assert (
        answered_review([submitted("one", "other", 9)], ALLOWED, PARTICIPANTS, REF)
        is None
    )
    assert answered_review([], ALLOWED, PARTICIPANTS, REF) is None


def test_pending_review_read_from_the_host_is_not_answered() -> None:
    author = {"__typename": "User", "login": "reviewer"}
    comments: dict[str, list[object]] = {"nodes": []}
    nodes = [
        {"id": "done", "author": author, "submittedAt": "2026-11-22T09:00:00Z"},
        {"id": "pending", "author": author, "submittedAt": None},
    ]
    nodes = [{**node, "comments": comments} for node in nodes]
    connection = {"pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": nodes}
    pull_request = {"reviews": connection}
    stdout = json.dumps({"data": {"repository": {"pullRequest": pull_request}}})
    call = ExpectedCall(reviews_argv(PAGE_SIZE), result(stdout))
    host = GitHubHost(ReplayingCommandRunner([call]), PAGE_SIZE)
    answered = answered_review(host.read_reviews(REF), ALLOWED, PARTICIPANTS, REF)
    assert answered is not None and answered.id == "done"


MARKED = f"<!-- squadron-finding: {pull_request_key(REF)} sha=abc id=1 -->\nText"


def own(review_id: str, hour: int, body: str | None = MARKED) -> SubmittedReview:
    review = submitted(review_id, PARTICIPANTS.writer, hour)
    return replace(review, first_comment_body=body)


def pick(
    *reviews: SubmittedReview, reviewers: list[str] = ALLOWED
) -> SubmittedReview | None:
    return answered_review(reviews, reviewers, PARTICIPANTS, REF)


def test_the_later_of_a_squadron_and_a_reviewer_review_is_answered() -> None:
    squadron, reviewer = own("sq", 12), submitted("rv", "reviewer", 9)
    assert pick(squadron, reviewer) == squadron

    later = submitted("rv2", "reviewer", 15)
    assert pick(squadron, later) == later


@pytest.mark.parametrize("body", ["Done, thanks.", None])
def test_unmarked_review_by_the_operator_is_not_a_candidate(body: str | None) -> None:
    assert pick(own("mine", 9, body)) is None
    assert pick(own("mine", 9, body), reviewers=[PARTICIPANTS.writer]) is None


def test_squadron_review_counts_with_no_reviewers() -> None:
    squadron = own("sq", 9)
    assert pick(squadron, reviewers=[]) == squadron


def record_naming(review_id: str | None) -> RoundRecordLookup:
    rounds = (
        [recorded_round(1, RoundState.FINISHED, review_id=review_id)]
        if review_id
        else []
    )
    record = RoundRecord(schema_version=SCHEMA_VERSION, rounds=rounds)
    return RoundRecordLookup(record, None, 0, None)


def test_reply_reviews_after_a_named_squadron_review_start_nothing() -> None:
    squadron = own("sq", 9)
    due = pick(squadron, own("reply", 12, "Fixed."))

    assert due == squadron
    with pytest.raises(RoundRefusedError):
        check_unattended_round(record_naming("sq"), due)


def test_squadron_review_from_before_is_due_without_a_record() -> None:
    squadron = own("sq", 9)

    assert check_unattended_round(record_naming(None), pick(squadron)) == squadron


def test_recorded_reviews_answer_the_squadron_one() -> None:
    recorded = load_fixture("squadron-reviews.json")
    call = ExpectedCall(reviews_argv(PAGE_SIZE), result(recorded))
    host = GitHubHost(ReplayingCommandRunner([call]), PAGE_SIZE)
    reviews = host.read_reviews(REF)
    ref = PullRequestRef("github.com", "example-owner", "example-repo-1", 20)

    answered = answered_review(
        reviews, [], Participants("github.com", "example-owner", "example-owner"), ref
    )

    assert answered == reviews[1]


@pytest.mark.parametrize(
    ("author", "is_candidate"),
    [("the-agent", True), ("the-owner", True), ("a-third-person", False)],
)
def test_whose_squadron_review_counts_on_another_persons_pull_request(
    author: str, is_candidate: bool
) -> None:
    shared = Participants("github.com", "the-agent", "the-owner")
    review = replace(submitted("sq", author, 9), first_comment_body=MARKED)

    picked = answered_review([review], ALLOWED, shared, REF)

    assert picked == (review if is_candidate else None)
