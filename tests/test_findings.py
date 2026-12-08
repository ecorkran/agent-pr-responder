from datetime import UTC, datetime

import pytest

from agent_review.errors import FindingError
from agent_review.findings import select_findings, unanswered_findings
from agent_review.host.port import Operator, ReviewThread, ThreadComment

# Values taken from the recorded threads fixture (cli/cli#15081).
REVIEWER = "copilot-pull-request-reviewer"
REVIEWERS = [REVIEWER]
OPERATOR = Operator("github.com", "operator-login")
URL = "https://github.com/cli/cli/pull/15081#discussion_r4603268588"
CREATED = datetime(2026, 11, 17, 17, 25, 16, tzinfo=UTC)


def comment(author: str | None, body: str = "body", url: str = URL) -> ThreadComment:
    return ThreadComment(author_login=author, body=body, created_at=CREATED, url=url)


def thread(
    *comments: ThreadComment,
    id: str = "PRRT_kwDODKw3uc64kEVt",
    is_resolved: bool = False,
    is_outdated: bool = False,
    comments_truncated: bool = False,
) -> ReviewThread:
    return ReviewThread(
        id=id,
        is_resolved=is_resolved,
        is_outdated=is_outdated,
        path="pkg/cmd/event/shared/hint.go",
        line=35,
        comments=comments,
        comments_truncated=comments_truncated,
    )


def test_resolved_thread_is_dropped() -> None:
    selection = select_findings(
        [thread(comment(REVIEWER), is_resolved=True)], REVIEWERS, OPERATOR
    )
    assert selection.findings == () and selection.excluded == ()


def test_allowed_reviewer_thread_is_a_finding() -> None:
    selection = select_findings([thread(comment(REVIEWER))], REVIEWERS, OPERATOR)
    (finding,) = selection.findings
    assert finding.url == URL
    assert finding.path == "pkg/cmd/event/shared/hint.go"
    assert finding.line == 35
    assert not finding.is_outdated and not finding.answered


@pytest.mark.parametrize("author", ["someone-else", None])
def test_other_and_deleted_authors_are_excluded(author: str | None) -> None:
    other = thread(comment(author))
    selection = select_findings([other], REVIEWERS, OPERATOR)
    assert selection.findings == ()
    assert selection.excluded == (other,)


def test_outdated_thread_is_a_finding_with_flag() -> None:
    selection = select_findings(
        [thread(comment(REVIEWER), is_outdated=True)], REVIEWERS, OPERATOR
    )
    assert selection.findings[0].is_outdated


def test_answered_finding() -> None:
    answered = thread(comment(REVIEWER), comment("Operator-Login"), id="T1")
    open_one = thread(comment(REVIEWER), id="T2")
    selection = select_findings([answered, open_one], REVIEWERS, OPERATOR)
    assert [f.answered for f in selection.findings] == [True, False]
    assert [f.thread_id for f in unanswered_findings(selection)] == ["T2"]


def test_trusted_flags() -> None:
    selection = select_findings(
        [thread(comment(REVIEWER), comment("operator-login"), comment("stranger"))],
        REVIEWERS,
        OPERATOR,
    )
    assert [c.trusted for c in selection.findings[0].comments] == [True, True, False]


def test_truncated_finding_raises() -> None:
    with pytest.raises(FindingError, match=URL):
        select_findings(
            [thread(comment(REVIEWER), comments_truncated=True)], REVIEWERS, OPERATOR
        )


def test_unresolved_thread_without_comments_raises() -> None:
    with pytest.raises(FindingError, match="PRRT_kwDODKw3uc64kEVt"):
        select_findings([thread()], REVIEWERS, OPERATOR)


def test_truncated_resolved_and_excluded_threads_do_not_raise() -> None:
    resolved = thread(comment(REVIEWER), is_resolved=True, comments_truncated=True)
    excluded = thread(comment("stranger"), comments_truncated=True)
    selection = select_findings([resolved, excluded], REVIEWERS, OPERATOR)
    assert selection.excluded == (excluded,)
