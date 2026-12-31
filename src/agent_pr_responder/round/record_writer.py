"""The writer of a pull request's round record."""

from __future__ import annotations

from agent_pr_responder.host.port import HostPort
from agent_pr_responder.round_context import PullRequestContext
from agent_pr_responder.round_record import RoundRecordWriter


def record_writer(host: HostPort, context: PullRequestContext) -> RoundRecordWriter:
    """Start a writer from the record the context read.

    Raises:
        RoundRecordError: the record cannot be read.
    """
    return RoundRecordWriter(
        host,
        context.ref,
        context.participants,
        context.pull_request.id,
        context.round_record,
    )
