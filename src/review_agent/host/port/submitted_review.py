"""A review that was submitted on a pull request."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class SubmittedReview:
    """One submitted review; `author_login` is None for a deleted account."""

    id: str
    author_login: str | None
    submitted_at: datetime
