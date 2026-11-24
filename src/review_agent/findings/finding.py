"""One finding."""

from __future__ import annotations

from dataclasses import dataclass

from review_agent.findings.finding_comment import FindingComment


@dataclass(frozen=True)
class Finding:
    """An unresolved thread started by an allowed reviewer.

    `answered` is set when the last comment is the operator's.
    """

    thread_id: str
    path: str
    line: int | None
    is_outdated: bool
    url: str
    comments: tuple[FindingComment, ...]
    answered: bool
