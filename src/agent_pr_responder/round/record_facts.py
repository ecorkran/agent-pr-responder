"""What the round record says about the round a run is in (design D3, D7)."""

from __future__ import annotations

from agent_pr_responder.host.port import SubmittedReview
from agent_pr_responder.round_record import Round, RoundRecordLookup


def last_round(lookup: RoundRecordLookup) -> Round | None:
    """The record's last round; None when it holds none."""
    if lookup.record is None or not lookup.record.rounds:
        return None
    return lookup.record.rounds[-1]


def next_round_number(lookup: RoundRecordLookup) -> int:
    """One more than the number of rounds recorded."""
    return 1 + (0 if lookup.record is None else len(lookup.record.rounds))


def is_unrecorded_review(
    review: SubmittedReview | None, lookup: RoundRecordLookup
) -> bool:
    """Whether there is a review that the last round does not name."""
    if review is None:
        return False
    last = last_round(lookup)
    return last is None or last.review_id != review.id
