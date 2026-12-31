"""The watch decision (slice 103 design, D2). No I/O."""

from __future__ import annotations

from datetime import datetime

from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.host.port import SubmittedReview
from agent_pr_responder.logins import DELETED_ACCOUNT
from agent_pr_responder.round import (
    check_round_can_start,
    check_unattended_round,
    is_squadron_review,
)
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.utc_time import format_utc
from agent_pr_responder.watch.watch_decision import WatchDecision

_REVIEW_KIND = "review"
_SQUADRON_REVIEW_KIND = "Squadron review"


def decide_watch(
    context: RoundContext, review: SubmittedReview | None, now: datetime
) -> WatchDecision:
    """Run a round for a crashed round to close or a due review; else do not.

    `review` is the answered review. Nothing is raised: a refusal is the
    decision, and its message the explanation.
    """
    try:
        crashed = check_round_can_start(
            context.repository,
            context.participants,
            context.pull_request,
            context.round_record,
            now,
        )
        if crashed is not None:
            return WatchDecision(
                True, f"round {crashed.number} will be closed as crashed"
            )
        due = check_unattended_round(context.round_record, review)
    except RoundRefusedError as error:
        # Not raised and not logged: "no round" is an ordinary answer, and the
        # watcher prints the message.
        return WatchDecision(False, str(error))
    author = due.author_login or DELETED_ACCOUNT
    kind = (
        _SQUADRON_REVIEW_KIND
        if is_squadron_review(due, context.participants, context.ref)
        else _REVIEW_KIND
    )
    return WatchDecision(
        True,
        f"{kind} {due.id} by {author}, submitted {format_utc(due.submitted_at)}",
        is_job=True,
    )
