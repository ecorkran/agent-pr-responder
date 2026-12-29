"""The reason recorded when a round is handed to a person (design D8)."""

from __future__ import annotations

from pathlib import Path

from agent_pr_responder.errors import AgentPrResponderError

REASON_LIMIT = 300
STATE_DIRECTORY_MARK = "{state}"
HOME_MARK = "~"


def hand_off_reason(error: AgentPrResponderError, state_dir: Path, home: Path) -> str:
    """The error's first line, without the operator's directories, cut short.

    The record is a comment others read, and git's errors name directories under
    the operator's home.
    """
    lines = str(error).splitlines()
    first = lines[0] if lines else ""
    # The state directory is often under the home directory, so it goes first.
    first = first.replace(str(state_dir), STATE_DIRECTORY_MARK)
    first = first.replace(str(home), HOME_MARK)
    return first[:REASON_LIMIT]


def needs_person_reason(count: int, total: int) -> str:
    """The reason for a round whose verdicts need a person."""
    findings = "finding" if total == 1 else "findings"
    needs = "needs" if count == 1 else "need"
    return f"{count} of {total} {findings} {needs} a person"
