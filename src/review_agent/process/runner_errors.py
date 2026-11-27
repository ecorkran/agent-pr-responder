"""The errors a CommandRunner raises, for handlers that catch all of them."""

from __future__ import annotations

from review_agent.errors import (
    CommandDirectoryError,
    CommandOutputError,
    CommandStartError,
    CommandTimedOutError,
)

RUNNER_ERRORS = (
    CommandStartError,
    CommandTimedOutError,
    CommandOutputError,
    CommandDirectoryError,
)
