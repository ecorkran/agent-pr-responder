"""The one way agent-pr-responder prints a time."""

from __future__ import annotations

from datetime import UTC, datetime

TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


def format_utc(moment: datetime) -> str:
    """Return an aware time in UTC, to the second."""
    return moment.astimezone(UTC).strftime(TIME_FORMAT)
