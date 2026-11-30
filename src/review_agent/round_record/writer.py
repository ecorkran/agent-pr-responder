"""Write rounds into the pull request's record comment (slice 102 design, D7)."""

from __future__ import annotations

import logging

from review_agent.errors import ReviewAgentError
from review_agent.host.port import HostPort, Operator, PullRequestComment
from review_agent.round_record.find import find_round_record
from review_agent.round_record.lookup import RoundRecordLookup
from review_agent.round_record.render import render_round_record
from review_agent.round_record.round import Round
from review_agent.round_record.round_record import SCHEMA_VERSION, RoundRecord
from review_agent.target import PullRequestRef

logger = logging.getLogger(__name__)


class RoundRecordWriter:
    """The one holder of the record comment and of the record in it."""

    def __init__(
        self,
        host: HostPort,
        ref: PullRequestRef,
        operator: Operator,
        pull_request_id: str,
        lookup: RoundRecordLookup,
    ) -> None:
        """Start from the record `lookup` found.

        Raises:
            RoundRecordError: the record cannot be read.
        """
        self._host = host
        self._ref = ref
        self._operator = operator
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
        record = self._record_with(round_)
        body = render_round_record(record)
        try:
            if self._comment is None:
                self._comment = self._host.create_comment(
                    self._ref, self._pull_request_id, body
                )
            else:
                self._host.update_comment(self._ref, self._comment.id, body)
        except ReviewAgentError:
            # The host may have applied the write, so what it holds is unknown:
            # the next write reads it again before writing.
            logger.exception("writing round %d to the record failed", round_.number)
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
        self._take(find_round_record(comments, self._operator))
        self._stale = False

    def _take(self, lookup: RoundRecordLookup) -> None:
        if lookup.error is not None:
            raise lookup.error
        self._comment = lookup.comment
        self._record = lookup.record
