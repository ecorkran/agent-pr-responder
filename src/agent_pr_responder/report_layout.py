"""The two line forms of the reports. No I/O."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.logins import DELETED_ACCOUNT
from agent_pr_responder.participants import Participants
from agent_pr_responder.terminal_escape import escape_control_characters as escape

LABEL_WIDTH = 14
LIST_INDENT = "  "


def labelled(label: str, value: str) -> str:
    """`value` in the column after `label`."""
    return f"{label:<{LABEL_WIDTH}}{value}".rstrip()


def writer_lines(participants: Participants) -> list[str]:
    """Who the agent writes as and, when that is another account, for whom."""
    writer = f"{escape(participants.writer)} on {escape(participants.host)}"
    if participants.is_one_person:
        return [labelled("Operator", writer)]
    owner = participants.owner or DELETED_ACCOUNT
    return [labelled("Writes as", writer), labelled("On behalf of", escape(owner))]


def both_names(participants: Participants) -> str:
    """The accounts whose Squadron threads and answers count."""
    if participants.is_one_person or participants.owner is None:
        return escape(participants.writer)
    return f"{escape(participants.writer)} or {escape(participants.owner)}"


def listed(heading: str, lines: Sequence[str]) -> str:
    """`heading`, then each line indented under it."""
    return "\n".join([heading, *(LIST_INDENT + line for line in lines)])
