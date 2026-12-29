"""One-line, escaped log records for stderr."""

from __future__ import annotations

import logging

from agent_pr_responder.terminal_escape import escape_control_characters


class OneLineFormatter(logging.Formatter):
    """Writes `{logger name}: {message}`, escaped, never with a traceback."""

    def format(self, record: logging.LogRecord) -> str:
        """Return the record as one escaped line, ignoring exc_info and stack_info."""
        return escape_control_characters(f"{record.name}: {record.getMessage()}")
