"""Findings built by hand, for worker and round tests."""

from __future__ import annotations

from datetime import UTC, datetime

from agent_pr_responder.findings import Finding, FindingComment
from agent_pr_responder.host.port import ThreadComment

CREATED_AT = datetime(2026, 11, 27, tzinfo=UTC)


def comment(author: str, body: str, trusted: bool = True) -> FindingComment:
    """A thread comment with its trust flag."""
    return FindingComment(
        ThreadComment(author, body, CREATED_AT, f"https://host/c/{author}"), trusted
    )


def finding(
    thread_id: str,
    path: str = "calc.py",
    line: int | None = 2,
    comments: tuple[FindingComment, ...] | None = None,
    outdated: bool = False,
) -> Finding:
    """An unanswered finding on `path`."""
    return Finding(
        thread_id=thread_id,
        path=path,
        line=line,
        is_outdated=outdated,
        url=f"https://github.com/o/n/pull/1#{thread_id}",
        comments=comments or (comment("reviewer", f"comment on {thread_id}"),),
        answered=False,
    )
