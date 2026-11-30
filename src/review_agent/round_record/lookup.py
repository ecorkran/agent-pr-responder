"""The result of looking for the round record."""

from __future__ import annotations

from dataclasses import dataclass

from review_agent.errors import RoundRecordError
from review_agent.host.port import PullRequestComment
from review_agent.round_record.round_record import RoundRecord


@dataclass(frozen=True)
class RoundRecordLookup:
    """The record or the error reading it (at most one), and ignored comments.

    `comment` is the operator's record comment when there is exactly one.
    """

    record: RoundRecord | None
    error: RoundRecordError | None
    ignored_count: int
    comment: PullRequestComment | None
