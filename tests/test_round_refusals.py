from dataclasses import replace
from datetime import UTC, datetime

import pytest

from review_agent.errors import RoundRecordError, RoundRefusedError
from review_agent.host.port import (
    Operator,
    PullRequest,
    PullRequestState,
    RepositoryPermission,
)
from review_agent.round import check_round_can_start
from review_agent.round_record import (
    SCHEMA_VERSION,
    Round,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
)
from review_agent.target import PullRequestRef
from tests.support.config_text import repository_config

REF = PullRequestRef("github.com", "owner", "name", 7)
OPERATOR = Operator("github.com", "Operator-Login")
REPOSITORY = repository_config(["reviewer"])
ROUND_LIMIT = REPOSITORY.round_limit
STARTED_AT = datetime(2026, 11, 27, tzinfo=UTC)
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
    check_round_can_start(REPOSITORY, OPERATOR, pull_request, lookup)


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
