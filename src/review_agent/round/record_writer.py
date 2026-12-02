"""The writer of a pull request's round record."""

from __future__ import annotations

from review_agent.host.port import HostPort
from review_agent.round_context import RoundContext
from review_agent.round_record import RoundRecordWriter


def record_writer(host: HostPort, context: RoundContext) -> RoundRecordWriter:
    """Start a writer from the record the context read.

    Raises:
        RoundRecordError: the record cannot be read.
    """
    return RoundRecordWriter(
        host,
        context.ref,
        context.operator,
        context.pull_request.id,
        context.round_record,
    )
