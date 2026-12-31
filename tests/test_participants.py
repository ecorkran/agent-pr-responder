"""The writer and the owner of a pull request (slice 110 design, D4)."""

from __future__ import annotations

from dataclasses import dataclass, replace

import pytest

from agent_pr_responder.host.port import (
    Operator,
    PullRequestComment,
    SubmittedReview,
    ThreadComment,
)
from agent_pr_responder.participants import Authored, Participants
from tests.support.findings import CREATED_AT
from tests.support.workspace_setup import pull_request

WRITER = "the-agent"
OWNER = "the-owner"
SHARED = Participants("github.com", WRITER, OWNER)
ONE_PERSON = Participants.for_one_person(Operator("github.com", OWNER))


@dataclass(frozen=True)
class Item:
    """The least a participant can be asked about."""

    author_login: str | None


@pytest.mark.parametrize(
    ("participants", "login", "is_writer", "is_owner"),
    [
        (SHARED, WRITER, True, False),
        (SHARED, "The-Agent", True, False),
        (SHARED, OWNER, False, True),
        (SHARED, "THE-OWNER", False, True),
        (SHARED, "somebody", False, False),
        (SHARED, None, False, False),
        (ONE_PERSON, OWNER, True, True),
        (ONE_PERSON, "The-Owner", True, True),
        (ONE_PERSON, "somebody", False, False),
        (ONE_PERSON, None, False, False),
    ],
)
def test_who_an_author_is(
    participants: Participants, login: str | None, is_writer: bool, is_owner: bool
) -> None:
    item = Item(login)

    assert participants.is_writer(item) is is_writer
    assert participants.is_owner(item) is is_owner
    assert participants.takes_part(item) is (is_writer or is_owner)


@pytest.mark.parametrize("login", [WRITER, OWNER, "somebody", None])
def test_a_deleted_owner_is_nobody(login: str | None) -> None:
    participants = replace(SHARED, owner=None)

    assert not participants.is_owner(Item(login))
    assert participants.takes_part(Item(login)) is (login == WRITER)


@pytest.mark.parametrize(
    "item",
    [
        replace(pull_request("head"), author_login=OWNER),
        PullRequestComment("IC_1", OWNER, "body", CREATED_AT, "url"),
        ThreadComment(OWNER, "body", CREATED_AT, "url"),
        SubmittedReview("PRR_1", OWNER, CREATED_AT),
    ],
)
def test_every_host_value_with_an_author_can_be_asked_about(item: Authored) -> None:
    assert SHARED.is_owner(item)
    assert not SHARED.is_writer(item)
