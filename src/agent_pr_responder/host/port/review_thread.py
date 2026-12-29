"""One review thread on a pull request."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.host.port.thread_comment import ThreadComment


@dataclass(frozen=True)
class ReviewThread:
    """A review thread; `comments_truncated` is set when comments were cut off."""

    id: str
    is_resolved: bool
    is_outdated: bool
    path: str
    line: int | None
    comments: tuple[ThreadComment, ...]
    comments_truncated: bool
