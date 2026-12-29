"""Whether a `gh` call reads or writes, and how its failure is reported."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.errors import HostError, HostWriteError


@dataclass(frozen=True)
class CallKind:
    """The error a failed call raises and the words its message uses."""

    error: type[HostError] | type[HostWriteError]
    verb: str
    # Put before the call's name where the message does not otherwise say `verb`.
    prefix: str


READ_CALL = CallKind(HostError, "reading", "")
WRITE_CALL = CallKind(HostWriteError, "writing", "writing ")
