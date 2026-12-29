"""The runs that end before a worktree is opened (slice 102 design, D3)."""

from __future__ import annotations

from agent_pr_responder.host.port import SubmittedReview
from agent_pr_responder.round.check_round_can_start import CRASHED_ROUND_REASON
from agent_pr_responder.round.record_facts import is_unrecorded_review
from agent_pr_responder.round_record import (
    Round,
    RoundRecordLookup,
    RoundRecordWriter,
    RoundState,
)


def close_crashed_round(writer: RoundRecordWriter, crashed: Round, head: str) -> None:
    """Hand the crashed round to a person, its verdicts unchanged.

    `head` is the pull request's head as this run read it. A round with no
    `head_after` whose `head_before` differs from it gets it as `head_after`:
    a run killed after its push leaves a commit the record does not name.
    The head is read at closing, so it can also be a commit a person pushed
    after the kill. That is accepted (slice 103 design, D5).

    Raises:
        The errors of `RoundRecordWriter.write`.
    """
    update: dict[str, object] = {
        "state": RoundState.HANDED_TO_PERSON,
        "reason": CRASHED_ROUND_REASON,
    }
    if crashed.head_after is None and head != crashed.head_before:
        update["head_after"] = head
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
