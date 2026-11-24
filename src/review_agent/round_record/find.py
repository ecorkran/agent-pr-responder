"""Find the operator's round record among a pull request's comments."""

from __future__ import annotations

from collections.abc import Sequence

from review_agent.errors import RoundRecordError
from review_agent.host.port import Operator, PullRequestComment
from review_agent.logins import login_in
from review_agent.round_record.lookup import RoundRecordLookup
from review_agent.round_record.marker import ROUND_RECORD_MARKER
from review_agent.round_record.parse import parse_round_record


def find_round_record(
    comments: Sequence[PullRequestComment], operator: Operator
) -> RoundRecordLookup:
    """Return the operator's round record, or the error reading it."""
    marked = [comment for comment in comments if _is_record(comment)]
    own = [c for c in marked if login_in(c.author_login, [operator.login])]
    ignored_count = len(marked) - len(own)
    if not own:
        return RoundRecordLookup(record=None, error=None, ignored_count=ignored_count)
    if len(own) > 1:
        urls = ", ".join(comment.url for comment in own)
        error = RoundRecordError(
            f"more than one round record by {operator.login}: {urls}; "
            "delete all but one"
        )
        return RoundRecordLookup(record=None, error=error, ignored_count=ignored_count)
    try:
        record = parse_round_record(own[0])
    except RoundRecordError as error:
        # Returned, not raised: `findings` prints the report first, then raises it.
        return RoundRecordLookup(record=None, error=error, ignored_count=ignored_count)
    return RoundRecordLookup(record=record, error=None, ignored_count=ignored_count)


def _is_record(comment: PullRequestComment) -> bool:
    """Return whether the comment's first non-blank line is the marker."""
    for line in comment.body.splitlines():
        if line.strip():
            return line.strip() == ROUND_RECORD_MARKER
    return False
