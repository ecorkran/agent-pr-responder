"""One line for each thing watched, printed only when it changes."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime

from agent_pr_responder.terminal_escape import escape_control_characters
from agent_pr_responder.utc_time import format_utc


class PrintedLines:
    """Remembers the last line of each subject, and that for output alone."""

    def __init__(self, echo: Callable[[str], None], now: Callable[[], datetime]):
        """Print through `echo`, with the time of `now` before each line."""
        self._echo = echo
        self._now = now
        self._printed: dict[str, str] = {}

    def say(self, subject: str, text: str) -> None:
        """Print the subject's line unless it is the one last printed for it."""
        body = escape_control_characters(f"{subject}  {text}")
        if self._printed.get(subject) == body:
            return
        self._echo(f"{format_utc(self._now())}  {body}")
        self._printed[subject] = body

    def forget(self, is_gone: Callable[[str], bool]) -> None:
        """Drop the line of each subject that is no longer there."""
        for subject in list(self._printed):
            if is_gone(subject):
                del self._printed[subject]
