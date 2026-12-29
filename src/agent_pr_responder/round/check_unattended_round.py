"""Whether a round nobody asked for may start (slice 103 design, D2)."""

from __future__ import annotations

from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.host.port import SubmittedReview
from agent_pr_responder.round.ended_message import pull_request_ended
from agent_pr_responder.round.record_facts import last_round
from agent_pr_responder.round_record import RoundRecordLookup, RoundState


def check_unattended_round(
    round_record: RoundRecordLookup, review: SubmittedReview | None
) -> SubmittedReview:
    """Refuse what holds for the watcher only: an outcome, a hand-off, no due review.

    An outcome on the last round means the end rule ended the pull request
    (slice 104, D6); it is checked first.

    Call it after `check_round_can_start`, which refuses a record that cannot
    be read: here such a record would look like no record.

    Returns:
        The due review.

    Raises:
        RoundRefusedError: naming the cause.
    """
    last = last_round(round_record)
    if last is not None and last.outcome is not None:
        raise RoundRefusedError(pull_request_ended(last.outcome.result))
    if last is not None and last.state is RoundState.HANDED_TO_PERSON:
        raise RoundRefusedError(f"round {last.number} was handed to a person")
    if review is not None and _is_due(review, round_record):
        return review
    detail = ""
    if last is not None and last.review_id is not None:
        detail = f"; the round record names review {last.review_id}"
    raise RoundRefusedError(f"no review is due{detail}")


def _is_due(review: SubmittedReview, round_record: RoundRecordLookup) -> bool:
    """A review no round names, no older than any the record names."""
    rounds = [] if round_record.record is None else round_record.record.rounds
    if any(r.review_id == review.id for r in rounds):
        return False
    named = [r.review_submitted_at for r in rounds if r.review_submitted_at is not None]
    return not named or review.submitted_at >= max(named)
