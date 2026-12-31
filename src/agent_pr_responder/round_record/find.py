"""Find the agent's round record among a pull request's comments."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.errors import RoundRecordError
from agent_pr_responder.host.port import PullRequestComment
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_record.lookup import RoundRecordLookup
from agent_pr_responder.round_record.marker import READABLE_ROUND_RECORD_MARKERS
from agent_pr_responder.round_record.parse import parse_round_record


def find_round_record(
    comments: Sequence[PullRequestComment], participants: Participants
) -> RoundRecordLookup:
    """Return the writer's round record, or the error reading it."""
    marked = [comment for comment in comments if _is_record(comment)]
    own = [c for c in marked if participants.is_writer(c)]
    ignored_count = len(marked) - len(own)
    if not own:
        return RoundRecordLookup(None, None, ignored_count, None)
    if len(own) > 1:
        urls = ", ".join(comment.url for comment in own)
        error = RoundRecordError(
            f"more than one round record by {participants.writer}: {urls}; "
            "delete all but one"
        )
        return RoundRecordLookup(None, error, ignored_count, None)
    try:
        record = parse_round_record(own[0])
    except RoundRecordError as error:
        # Returned, not raised: `findings` prints the report first, then raises it.
        return RoundRecordLookup(None, error, ignored_count, own[0])
    return RoundRecordLookup(record, None, ignored_count, own[0])


def find_owner_record(
    comments: Sequence[PullRequestComment], participants: Participants
) -> PullRequestComment | None:
    """A round record of the owner's own instance, or None.

    Only where an app writes: for one person, the owner's record is the writer's.
    """
    if not participants.writer_is_app:
        return None
    records = (c for c in comments if _is_record(c) and participants.is_owner(c))
    return next(records, None)


def _is_record(comment: PullRequestComment) -> bool:
    """Return whether the comment's first non-blank line is a record's marker."""
    for line in comment.body.splitlines():
        if line.strip():
            return line.strip() in READABLE_ROUND_RECORD_MARKERS
    return False
