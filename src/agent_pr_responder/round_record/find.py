"""Find the operator's round record among a pull request's comments."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.errors import RoundRecordError
from agent_pr_responder.host.port import Operator, PullRequestComment
from agent_pr_responder.logins import login_in
from agent_pr_responder.round_record.lookup import RoundRecordLookup
from agent_pr_responder.round_record.marker import READABLE_ROUND_RECORD_MARKERS
from agent_pr_responder.round_record.parse import parse_round_record


def find_round_record(
    comments: Sequence[PullRequestComment], operator: Operator
) -> RoundRecordLookup:
    """Return the operator's round record, or the error reading it."""
    marked = [comment for comment in comments if _is_record(comment)]
    own = [c for c in marked if login_in(c.author_login, [operator.login])]
    ignored_count = len(marked) - len(own)
    if not own:
        return RoundRecordLookup(None, None, ignored_count, None)
    if len(own) > 1:
        urls = ", ".join(comment.url for comment in own)
        error = RoundRecordError(
            f"more than one round record by {operator.login}: {urls}; "
            "delete all but one"
        )
        return RoundRecordLookup(None, error, ignored_count, None)
    try:
        record = parse_round_record(own[0])
    except RoundRecordError as error:
        # Returned, not raised: `findings` prints the report first, then raises it.
        return RoundRecordLookup(None, error, ignored_count, own[0])
    return RoundRecordLookup(record, None, ignored_count, own[0])


def _is_record(comment: PullRequestComment) -> bool:
    """Return whether the comment's first non-blank line is a record's marker."""
    for line in comment.body.splitlines():
        if line.strip():
            return line.strip() in READABLE_ROUND_RECORD_MARKERS
    return False
