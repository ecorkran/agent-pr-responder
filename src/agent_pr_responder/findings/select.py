"""Select findings from review threads."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.errors import FindingError
from agent_pr_responder.findings.finding import Finding
from agent_pr_responder.findings.finding_comment import FindingComment
from agent_pr_responder.findings.finding_selection import FindingSelection
from agent_pr_responder.host.port import THREAD_COMMENTS_LIMIT, Operator, ReviewThread
from agent_pr_responder.logins import login_in
from agent_pr_responder.squadron_marker import is_squadron_comment
from agent_pr_responder.target import PullRequestRef


def select_findings(
    threads: Sequence[ReviewThread],
    reviewers: Sequence[str],
    operator: Operator,
    ref: PullRequestRef,
) -> FindingSelection:
    """Split the unresolved threads into findings and excluded threads.

    For a thread the operator's login started only Squadron's marker for `ref`
    counts, whatever `reviewers` holds (slice 108, D2).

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
        first = thread.comments[0]
        from_operator = login_in(first.author_login, [operator.login])
        wanted = (
            is_squadron_comment(first.body, ref)
            if from_operator
            else login_in(first.author_login, reviewers)
        )
        if wanted:
            findings.append(_to_finding(thread, reviewers, operator, from_operator))
        else:
            excluded.append(thread)
    return FindingSelection(findings=tuple(findings), excluded=tuple(excluded))


def unanswered_findings(selection: FindingSelection) -> list[Finding]:
    """Return the findings the operator has not answered."""
    return [finding for finding in selection.findings if not finding.answered]


def _to_finding(
    thread: ReviewThread,
    reviewers: Sequence[str],
    operator: Operator,
    from_squadron: bool,
) -> Finding:
    """Build a finding from a thread that was selected."""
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
        answered=len(thread.comments) > 1
        and login_in(thread.comments[-1].author_login, [operator.login]),
        from_squadron=from_squadron,
    )
