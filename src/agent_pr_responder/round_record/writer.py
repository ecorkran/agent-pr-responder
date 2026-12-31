"""Write rounds into the pull request's record comment (slice 102 design, D7)."""

from __future__ import annotations

import logging

from agent_pr_responder.errors import AgentPrResponderError, RoundRecordError
from agent_pr_responder.host.port import HostPort, PullRequestComment
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_record.find import find_round_record
from agent_pr_responder.round_record.lookup import RoundRecordLookup
from agent_pr_responder.round_record.outcome import Outcome
from agent_pr_responder.round_record.render import render_round_record
from agent_pr_responder.round_record.round import Round
from agent_pr_responder.round_record.round_record import SCHEMA_VERSION, RoundRecord
from agent_pr_responder.target import PullRequestRef

logger = logging.getLogger(__name__)


class RoundRecordWriter:
    """The one holder of the record comment and of the record in it."""

    def __init__(
        self,
        host: HostPort,
        ref: PullRequestRef,
        participants: Participants,
        pull_request_id: str,
        lookup: RoundRecordLookup,
    ) -> None:
        """Start from the record `lookup` found.

        Raises:
            RoundRecordError: the record cannot be read.
        """
        self._host = host
        self._ref = ref
        self._participants = participants
        self._pull_request_id = pull_request_id
        # Whether a failed write left the host's comment unknown.
        self._stale = False
        self._comment: PullRequestComment | None = None
        self._record: RoundRecord | None = None
        self._take(lookup)

    @property
    def comment_url(self) -> str | None:
        """The record comment's URL; None while there is no comment."""
        return None if self._comment is None else self._comment.url

    def write(self, round_: Round) -> None:
        """Put `round_` into the record, replacing the round with its number.

        Raises:
            HostError | RoundRecordError: the record had to be read again and
                could not be; nothing is written.
            HostWriteError: the comment was not written, or the host did not
                say so. A runner error is raised as it comes.
        """
        if self._stale:
            self._read_again()
        self._put(self._record_with(round_), f"round {round_.number}")

    def write_outcome(self, outcome: Outcome) -> None:
        """Put `outcome` on the last round of the record (slice 104, D4).

        Raises:
            RoundRecordError: the record holds no round (callers check first),
                or it had to be read again and could not be.
            HostError: the record had to be read again and could not be.
            HostWriteError: as for `write`.
        """
        if self._stale:
            self._read_again()
        if self._record is None or not self._record.rounds:
            raise RoundRecordError("cannot record an outcome: the record has no round")
        *earlier, last = self._record.rounds
        record = RoundRecord(
            schema_version=SCHEMA_VERSION,
            rounds=[*earlier, last.model_copy(update={"outcome": outcome})],
        )
        self._put(record, f"the {outcome.result} outcome of round {last.number}")

    def _put(self, record: RoundRecord, what: str) -> None:
        """Create or update the comment with `record`; a failure marks it stale."""
        body = render_round_record(record)
        try:
            if self._comment is None:
                self._comment = self._host.create_comment(
                    self._ref, self._pull_request_id, body
                )
            else:
                self._host.update_comment(self._ref, self._comment.id, body)
        except AgentPrResponderError:
            # The host may have applied the write, so what it holds is unknown:
            # the next write reads it again before writing.
            logger.exception("writing %s to the record failed", what)
            self._stale = True
            raise
        self._record = record

    def _record_with(self, round_: Round) -> RoundRecord:
        rounds = [] if self._record is None else list(self._record.rounds)
        for index, existing in enumerate(rounds):
            if existing.number == round_.number:
                rounds[index] = round_
                break
        else:
            rounds.append(round_)
        return RoundRecord(schema_version=SCHEMA_VERSION, rounds=rounds)

    def _read_again(self) -> None:
        comments = self._host.read_comments(self._ref)
        self._take(find_round_record(comments, self._participants))
        self._stale = False

    def _take(self, lookup: RoundRecordLookup) -> None:
        if lookup.error is not None:
            raise lookup.error
        self._comment = lookup.comment
        self._record = lookup.record
