"""Why the worker was called."""

from __future__ import annotations

from enum import StrEnum


class WorkerCallReason(StrEnum):
    """The four worker calls a round can make (design Data Flow step 5)."""

    ANSWER = "answer"
    RETRY = "retry"
    AFTER_OWN_REVIEW = "after own review"
    AFTER_FAILED_CHECKS = "after failed checks"
