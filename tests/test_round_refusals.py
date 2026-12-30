from dataclasses import replace
from datetime import UTC, datetime, timedelta

import pytest

from agent_pr_responder.errors import RoundRecordError, RoundRefusedError
from agent_pr_responder.host.port import (
    PullRequest,
    PullRequestState,
    RepositoryPermission,
)
from agent_pr_responder.participants import Participants
from agent_pr_responder.round import check_round_can_start
from agent_pr_responder.round_record import (
    SCHEMA_VERSION,
    Round,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
)
from agent_pr_responder.target import PullRequestRef
from tests.support.config_text import repository_config

REF = PullRequestRef("github.com", "owner", "name", 7)
PARTICIPANTS = Participants("github.com", "Operator-Login", "Operator-Login")
REPOSITORY = repository_config(["reviewer"])
ROUND_LIMIT = REPOSITORY.round_limit
STARTED_AT = datetime(2026, 11, 27, tzinfo=UTC)
WITHIN_AGE = STARTED_AT + timedelta(hours=1)
ALLOWED = PullRequest(
    REF,
    "https://github.com/owner/name/pull/7",
    "Title",
    PullRequestState.OPEN,
    "operator-login",
    "branch",
    "abc123",
    False,
    RepositoryPermission.WRITE,
    "PR_node_id",
    "main",
    False,
)
NO_RECORD = RoundRecordLookup(None, None, 0, None)


def rounds(*states: RoundState) -> RoundRecordLookup:
    record = RoundRecord(
        schema_version=SCHEMA_VERSION,
        rounds=[
            Round(number=index + 1, state=state, head_before="h", started_at=STARTED_AT)
            for index, state in enumerate(states)
        ],
    )
    return RoundRecordLookup(record, None, 0, None)


def check(
    pull_request: PullRequest = ALLOWED, lookup: RoundRecordLookup = NO_RECORD
) -> None:
    check_round_can_start(REPOSITORY, PARTICIPANTS, pull_request, lookup, WITHIN_AGE)


REFUSALS: list[tuple[str, PullRequest, RoundRecordLookup, str]] = [
    ("merged", replace(ALLOWED, state=PullRequestState.MERGED), NO_RECORD, "merged"),
    ("closed", replace(ALLOWED, state=PullRequestState.CLOSED), NO_RECORD, "closed"),
    ("other author", replace(ALLOWED, author_login="someone"), NO_RECORD, "someone"),
    ("no author", replace(ALLOWED, author_login=None), NO_RECORD, "deleted account"),
    ("fork", replace(ALLOWED, is_cross_repository=True), NO_RECORD, "fork"),
    (
        "read permission",
        replace(ALLOWED, viewer_permission=RepositoryPermission.READ),
        NO_RECORD,
        "READ permission",
    ),
    (
        "record error",
        ALLOWED,
        RoundRecordLookup(None, RoundRecordError("bad json"), 0, None),
        "bad json",
    ),
    ("last round started", ALLOWED, rounds(RoundState.STARTED), "still recorded"),
    (
        "round limit reached",
        ALLOWED,
        rounds(*[RoundState.FINISHED] * ROUND_LIMIT),
        "the limit is",
    ),
]


@pytest.mark.parametrize(
    ("pull_request", "lookup", "message"),
    [(pr, lookup, message) for _, pr, lookup, message in REFUSALS],
    ids=[name for name, _, _, _ in REFUSALS],
)
def test_each_refusal(
    pull_request: PullRequest, lookup: RoundRecordLookup, message: str
) -> None:
    with pytest.raises(RoundRefusedError, match=message):
        check(pull_request, lookup)


def test_first_refusal_wins() -> None:
    both = replace(ALLOWED, state=PullRequestState.MERGED, is_cross_repository=True)
    with pytest.raises(RoundRefusedError, match="merged"):
        check(both)


def test_permission_refusal_before_record_refusal() -> None:
    pull_request = replace(ALLOWED, viewer_permission=None)
    with pytest.raises(RoundRefusedError, match="no permission"):
        check(pull_request, rounds(RoundState.STARTED))


@pytest.mark.parametrize(
    "permission",
    [
        RepositoryPermission.ADMIN,
        RepositoryPermission.MAINTAIN,
        RepositoryPermission.WRITE,
    ],
)
def test_push_permissions_allowed(permission: RepositoryPermission) -> None:
    check(replace(ALLOWED, viewer_permission=permission))


@pytest.mark.parametrize(
    "permission", [RepositoryPermission.READ, RepositoryPermission.TRIAGE, None]
)
def test_other_permissions_refused(permission: RepositoryPermission | None) -> None:
    with pytest.raises(RoundRefusedError, match="needed to push"):
        check(replace(ALLOWED, viewer_permission=permission))


def test_under_the_limit_allowed() -> None:
    check(lookup=rounds(*[RoundState.FINISHED] * (ROUND_LIMIT - 1)))


def test_handed_to_person_round_under_limit_allowed() -> None:
    check(lookup=rounds(RoundState.HANDED_TO_PERSON))


def test_no_record_allowed() -> None:
    check()


def test_record_with_no_rounds_allowed() -> None:
    check(lookup=rounds())


def test_author_differing_in_case_allowed() -> None:
    check(replace(ALLOWED, author_login="OPERATOR-LOGIN"))


MAX_AGE = timedelta(seconds=REPOSITORY.crashed_round_age_seconds)
PAST_AGE = STARTED_AT + MAX_AGE + timedelta(seconds=1)


def start_check(
    now: datetime,
    pull_request: PullRequest = ALLOWED,
    lookup: RoundRecordLookup = NO_RECORD,
) -> Round | None:
    return check_round_can_start(REPOSITORY, PARTICIPANTS, pull_request, lookup, now)


def last_round(lookup: RoundRecordLookup) -> Round:
    assert lookup.record is not None
    return lookup.record.rounds[-1]


def test_unreadable_record_refused_before_everything() -> None:
    merged = replace(ALLOWED, state=PullRequestState.MERGED, is_cross_repository=True)
    lookup = RoundRecordLookup(None, RoundRecordError("bad json"), 0, None)
    with pytest.raises(RoundRefusedError, match="bad json"):
        start_check(PAST_AGE, merged, lookup)


@pytest.mark.parametrize(
    "pull_request",
    [
        ALLOWED,
        replace(ALLOWED, state=PullRequestState.CLOSED),
        replace(ALLOWED, author_login="someone"),
        replace(ALLOWED, is_cross_repository=True),
        replace(ALLOWED, viewer_permission=None),
    ],
    ids=["open", "closed", "other author", "fork", "no permission"],
)
def test_crashed_round_returned_before_pull_request_refusals(
    pull_request: PullRequest,
) -> None:
    lookup = rounds(RoundState.STARTED)
    assert start_check(PAST_AGE, pull_request, lookup) == last_round(lookup)


def test_crashed_round_returned_at_the_round_limit() -> None:
    finished = [RoundState.FINISHED] * (ROUND_LIMIT - 1)
    lookup = rounds(*finished, RoundState.STARTED)
    assert start_check(PAST_AGE, lookup=lookup) == last_round(lookup)


def test_younger_started_round_refused_with_the_age() -> None:
    age = str(REPOSITORY.crashed_round_age_seconds)
    with pytest.raises(RoundRefusedError, match=f"older than {age} seconds"):
        start_check(WITHIN_AGE, lookup=rounds(RoundState.STARTED))


def test_round_exactly_at_the_age_is_not_crashed() -> None:
    # A round is crashed only once it is older than the age.
    with pytest.raises(RoundRefusedError, match="still recorded as started"):
        start_check(STARTED_AT + MAX_AGE, lookup=rounds(RoundState.STARTED))


def test_old_round_that_is_not_started_is_not_returned() -> None:
    assert start_check(PAST_AGE, lookup=rounds(RoundState.FINISHED)) is None


def test_the_owners_pull_request_is_allowed_when_another_account_writes() -> None:
    shared = Participants("github.com", "the-agent", "operator-login")

    assert (
        check_round_can_start(REPOSITORY, shared, ALLOWED, NO_RECORD, WITHIN_AGE)
        is None
    )


def test_a_pull_request_that_is_not_the_owners_names_the_owner() -> None:
    shared = Participants("github.com", "the-agent", "the-owner")

    with pytest.raises(
        RoundRefusedError, match="by operator-login, not by the operator the-owner"
    ):
        check_round_can_start(REPOSITORY, shared, ALLOWED, NO_RECORD, WITHIN_AGE)
