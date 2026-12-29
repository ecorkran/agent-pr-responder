"""What only a real run holds."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.round.written_round import WrittenRound
from agent_pr_responder.round_record import RoundRecordWriter
from agent_pr_responder.workspace import CommitIdentity


@dataclass(frozen=True)
class RealRun:
    """The commit identity, the record's writer and what has been written."""

    identity: CommitIdentity
    writer: RoundRecordWriter
    written: WrittenRound
