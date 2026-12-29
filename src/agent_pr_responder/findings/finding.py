"""One finding."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.findings.finding_comment import FindingComment


@dataclass(frozen=True)
class Finding:
    """An unresolved thread a round answers.

    An allowed reviewer started it, or the operator's login did with Squadron's
    thread marker, and then `from_squadron` is set. `answered` is set when the
    thread has a reply and the last comment is the operator's (slice 108, D3).
    """

    thread_id: str
    path: str
    line: int | None
    is_outdated: bool
    url: str
    comments: tuple[FindingComment, ...]
    answered: bool
    from_squadron: bool = False
