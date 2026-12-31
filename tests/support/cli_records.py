"""Round-record comments for the CLI tests' replayed `gh` reads."""

from __future__ import annotations

import json
from datetime import UTC, datetime

from agent_pr_responder.host.github import PAGE_SIZE
from agent_pr_responder.round_record import (
    SCHEMA_VERSION,
    Round,
    RoundRecord,
    RoundState,
    render_round_record,
)
from tests.support.dry_round_setup import OPERATOR, URL
from tests.support.gh import comments_argv, result
from tests.support.replaying_runner import ExpectedCall

HEAD = "abc"
COMMENT_ID = "IC_1"


def finished_round(head_after: str | None) -> Round:
    """Round 1, finished, from head `HEAD`."""
    return Round(
        number=1,
        state=RoundState.FINISHED,
        head_before=HEAD,
        head_after=head_after,
        started_at=datetime(2026, 11, 27, tzinfo=UTC),
    )


def record_of(round_: Round) -> str:
    """The comment body of a record holding `round_`."""
    return render_round_record(
        RoundRecord(schema_version=SCHEMA_VERSION, rounds=[round_])
    )


def comments_call(body: str | None) -> ExpectedCall:
    """The comments read of `URL`: one comment by the operator, or none."""
    node = {
        "id": COMMENT_ID,
        "author": {"__typename": "User", "login": OPERATOR},
        "body": body,
        "createdAt": "2026-11-27T12:00:00Z",
        "url": f"{URL}#issuecomment-1",
    }
    connection = {
        "pageInfo": {"hasNextPage": False, "endCursor": None},
        "nodes": [] if body is None else [node],
    }
    page = {"data": {"repository": {"pullRequest": {"comments": connection}}}}
    return ExpectedCall(comments_argv(PAGE_SIZE), result(json.dumps(page)))
