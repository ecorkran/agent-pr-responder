"""What only a real run holds."""

from __future__ import annotations

from dataclasses import dataclass

from review_agent.round.written_round import WrittenRound
from review_agent.round_record import RoundRecordWriter
from review_agent.workspace import CommitIdentity


@dataclass(frozen=True)
class RealRun:
    """The commit identity, the record's writer and what has been written."""

    identity: CommitIdentity
    writer: RoundRecordWriter
    written: WrittenRound
