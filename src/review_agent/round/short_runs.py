"""The runs that end before a worktree is opened (slice 102 design, D3)."""

from __future__ import annotations

from review_agent.host.port import SubmittedReview
from review_agent.round.check_round_can_start import CRASHED_ROUND_REASON
from review_agent.round.record_facts import is_unrecorded_review
from review_agent.round_record import (
    Round,
    RoundRecordLookup,
    RoundRecordWriter,
    RoundState,
)


def close_crashed_round(writer: RoundRecordWriter, crashed: Round) -> None:
    """Hand the crashed round to a person, its verdicts and heads unchanged.

    Raises:
        The errors of `RoundRecordWriter.write`.
    """
    update = {"state": RoundState.HANDED_TO_PERSON, "reason": CRASHED_ROUND_REASON}
    writer.write(crashed.model_copy(update=update))


def record_nothing_to_answer(
    writer: RoundRecordWriter,
    started: Round,
    review: SubmittedReview | None,
    round_record: RoundRecordLookup,
) -> None:
    """Record `started` as finished with no verdicts, if its review is new.

    A review the last round names already, or no review, writes nothing: every
    round counts toward the limit.

    Raises:
        The errors of `RoundRecordWriter.write`.
    """
    if not is_unrecorded_review(review, round_record):
        return
    writer.write(started.model_copy(update={"state": RoundState.FINISHED}))
