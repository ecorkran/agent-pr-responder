"""A review that was submitted on a pull request."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class SubmittedReview:
    """One submitted review; `author_login` is None for a deleted account.

    `first_comment_body` is the text of the review's first line comment, or None
    for a review with no line comment.
    """

    id: str
    author_login: str | None
    submitted_at: datetime
    first_comment_body: str | None = None
    author_is_bot: bool = False
