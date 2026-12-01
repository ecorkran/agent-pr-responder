"""The watch decision (slice 103 design, D2). No I/O."""

from __future__ import annotations

from datetime import datetime

from review_agent.errors import RoundRefusedError
from review_agent.host.port import SubmittedReview
from review_agent.logins import DELETED_ACCOUNT
from review_agent.round import check_round_can_start, check_unattended_round
from review_agent.round_context import RoundContext
from review_agent.utc_time import format_utc
from review_agent.watch.watch_decision import WatchDecision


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
            context.operator,
            context.pull_request,
            context.round_record,
            now,
        )
        if crashed is not None:
            return WatchDecision(
                True, f"round {crashed.number} will be closed as crashed"
            )
        check_unattended_round(context.round_record, review)
    except RoundRefusedError as error:
        # Not raised and not logged: "no round" is an ordinary answer, and the
        # watcher prints the message.
        return WatchDecision(False, str(error))
    assert review is not None, "check_unattended_round refuses when there is none"
    author = review.author_login or DELETED_ACCOUNT
    return WatchDecision(
        True,
        f"review {review.id} by {author}, submitted {format_utc(review.submitted_at)}",
    )
