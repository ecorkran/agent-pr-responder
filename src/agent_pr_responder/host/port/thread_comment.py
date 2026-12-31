"""One comment in a review thread."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class ThreadComment:
    """A review-thread comment; `author_login` is None for a deleted user."""

    author_login: str | None
    body: str
    created_at: datetime
    url: str
    author_is_bot: bool = False
