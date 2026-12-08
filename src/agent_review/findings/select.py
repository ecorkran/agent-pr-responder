"""Select findings from review threads."""

from __future__ import annotations

from collections.abc import Sequence

from agent_review.errors import FindingError
from agent_review.findings.finding import Finding
from agent_review.findings.finding_comment import FindingComment
from agent_review.findings.finding_selection import FindingSelection
from agent_review.host.port import THREAD_COMMENTS_LIMIT, Operator, ReviewThread
from agent_review.logins import login_in


def select_findings(
    threads: Sequence[ReviewThread], reviewers: Sequence[str], operator: Operator
) -> FindingSelection:
    """Split the unresolved threads into findings and excluded threads.

    Raises:
        FindingError: an unresolved thread has no comments, or a finding's
            comments were truncated.
    """
    findings: list[Finding] = []
    excluded: list[ReviewThread] = []
    for thread in threads:
        if thread.is_resolved:
            continue
        if not thread.comments:
            raise FindingError(f"unresolved thread {thread.id} has no comments")
        if login_in(thread.comments[0].author_login, reviewers):
            findings.append(_to_finding(thread, reviewers, operator))
        else:
            excluded.append(thread)
    return FindingSelection(findings=tuple(findings), excluded=tuple(excluded))


def unanswered_findings(selection: FindingSelection) -> list[Finding]:
    """Return the findings the operator has not answered."""
    return [finding for finding in selection.findings if not finding.answered]


def _to_finding(
    thread: ReviewThread, reviewers: Sequence[str], operator: Operator
) -> Finding:
    """Build a finding from a thread an allowed reviewer started."""
    url = thread.comments[0].url
    if thread.comments_truncated:
        raise FindingError(
            f"finding {url} has more than {THREAD_COMMENTS_LIMIT} comments"
        )
    trusted_logins = [*reviewers, operator.login]
    return Finding(
        thread_id=thread.id,
        path=thread.path,
        line=thread.line,
        is_outdated=thread.is_outdated,
        url=url,
        comments=tuple(
            FindingComment(c, login_in(c.author_login, trusted_logins))
            for c in thread.comments
        ),
        answered=login_in(thread.comments[-1].author_login, [operator.login]),
    )
