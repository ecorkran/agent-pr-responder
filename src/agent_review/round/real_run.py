"""What only a real run holds."""

from __future__ import annotations

from dataclasses import dataclass

from agent_review.round.written_round import WrittenRound
from agent_review.round_record import RoundRecordWriter
from agent_review.workspace import CommitIdentity


@dataclass(frozen=True)
class RealRun:
    """The commit identity, the record's writer and what has been written."""

    identity: CommitIdentity
    writer: RoundRecordWriter
    written: WrittenRound
