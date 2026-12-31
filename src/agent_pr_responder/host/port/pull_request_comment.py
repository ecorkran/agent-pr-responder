"""One top-level comment on a pull request."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PullRequestComment:
    """A top-level comment; `author_login` is None for a deleted user."""

    id: str
    author_login: str | None
    body: str
    created_at: datetime
    url: str
    author_is_bot: bool = False
