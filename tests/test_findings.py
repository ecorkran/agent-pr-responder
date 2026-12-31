from datetime import UTC, datetime

import pytest

from agent_pr_responder.errors import FindingError
from agent_pr_responder.findings import (
    Finding,
    FindingSelection,
    select_findings,
    unanswered_findings,
)
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import ReviewThread, ThreadComment
from agent_pr_responder.participants import Participants
from agent_pr_responder.squadron_marker import pull_request_key
from agent_pr_responder.target import PullRequestRef
from tests.support.gh import REF as RECORDED_CALL_REF
from tests.support.gh import result, threads_argv
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)

# Values taken from the recorded threads fixture (cli/cli#15081).
REVIEWER = "copilot-pull-request-reviewer"
REVIEWERS = [REVIEWER]
PARTICIPANTS = Participants("github.com", "operator-login", "operator-login")
REF = PullRequestRef("github.com", "cli", "cli", 15081)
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
        [thread(comment(REVIEWER), is_resolved=True)], REVIEWERS, PARTICIPANTS, REF
    )
    assert selection.findings == () and selection.excluded == ()


def test_allowed_reviewer_thread_is_a_finding() -> None:
    selection = select_findings(
        [thread(comment(REVIEWER))], REVIEWERS, PARTICIPANTS, REF
    )
    (finding,) = selection.findings
    assert finding.url == URL
    assert finding.path == "pkg/cmd/event/shared/hint.go"
    assert finding.line == 35
    assert not finding.is_outdated and not finding.answered


@pytest.mark.parametrize("author", ["someone-else", None])
def test_other_and_deleted_authors_are_excluded(author: str | None) -> None:
    other = thread(comment(author))
    selection = select_findings([other], REVIEWERS, PARTICIPANTS, REF)
    assert selection.findings == ()
    assert selection.excluded == (other,)


def test_outdated_thread_is_a_finding_with_flag() -> None:
    selection = select_findings(
        [thread(comment(REVIEWER), is_outdated=True)], REVIEWERS, PARTICIPANTS, REF
    )
    assert selection.findings[0].is_outdated


def test_answered_finding() -> None:
    answered = thread(comment(REVIEWER), comment("Operator-Login"), id="T1")
    open_one = thread(comment(REVIEWER), id="T2")
    selection = select_findings([answered, open_one], REVIEWERS, PARTICIPANTS, REF)
    assert [f.answered for f in selection.findings] == [True, False]
    assert [f.thread_id for f in unanswered_findings(selection)] == ["T2"]


def test_trusted_flags() -> None:
    selection = select_findings(
        [thread(comment(REVIEWER), comment("operator-login"), comment("stranger"))],
        REVIEWERS,
        PARTICIPANTS,
        REF,
    )
    assert [c.trusted for c in selection.findings[0].comments] == [True, True, False]


def test_truncated_finding_raises() -> None:
    with pytest.raises(FindingError, match=URL):
        select_findings(
            [thread(comment(REVIEWER), comments_truncated=True)],
            REVIEWERS,
            PARTICIPANTS,
            REF,
        )


def test_unresolved_thread_without_comments_raises() -> None:
    with pytest.raises(FindingError, match="PRRT_kwDODKw3uc64kEVt"):
        select_findings([thread()], REVIEWERS, PARTICIPANTS, REF)


def test_truncated_resolved_and_excluded_threads_do_not_raise() -> None:
    resolved = thread(comment(REVIEWER), is_resolved=True, comments_truncated=True)
    excluded = thread(comment("stranger"), comments_truncated=True)
    selection = select_findings([resolved, excluded], REVIEWERS, PARTICIPANTS, REF)
    assert selection.excluded == (excluded,)


MARKER = f"<!-- squadron-finding: {pull_request_key(REF)} sha=abc id=1 -->\nText"
OTHER_MARKER = "<!-- squadron-finding: github.com/cli/cli#1 sha=abc id=1 -->"


def select(
    *threads: ReviewThread, reviewers: list[str] = REVIEWERS
) -> FindingSelection:
    return select_findings(list(threads), reviewers, PARTICIPANTS, REF)


@pytest.mark.parametrize(
    ("replies", "answered"),
    [
        ((), False),
        ((PARTICIPANTS.writer,), True),
        ((PARTICIPANTS.writer, "someone-else"), False),
    ],
)
def test_operator_squadron_thread(replies: tuple[str, ...], answered: bool) -> None:
    started = comment("Operator-Login", MARKER)
    (finding,) = select(thread(started, *(comment(r) for r in replies))).findings

    assert finding.from_squadron
    assert finding.answered is answered


@pytest.mark.parametrize(
    ("author", "body", "reviewers"),
    [
        (PARTICIPANTS.writer, "body", REVIEWERS),
        (PARTICIPANTS.writer, OTHER_MARKER, REVIEWERS),
        (PARTICIPANTS.writer, "body", [PARTICIPANTS.writer]),
        ("someone-else", MARKER, REVIEWERS),
    ],
)
def test_thread_that_is_left_out(author: str, body: str, reviewers: list[str]) -> None:
    left_out = thread(comment(author, body))

    selection = select(left_out, reviewers=reviewers)

    assert selection.findings == ()
    assert selection.excluded == (left_out,)


def test_marked_thread_by_a_reviewer_is_the_reviewers_finding() -> None:
    (finding,) = select(thread(comment(REVIEWER, MARKER))).findings

    assert not finding.from_squadron and not finding.answered


def test_resolved_and_outdated_squadron_threads() -> None:
    resolved = thread(comment(PARTICIPANTS.writer, MARKER), id="T1", is_resolved=True)
    outdated = thread(comment(PARTICIPANTS.writer, MARKER), id="T2", is_outdated=True)

    (finding,) = select(resolved, outdated).findings

    assert finding.thread_id == "T2" and finding.is_outdated


def test_recorded_squadron_threads() -> None:
    recorded = load_fixture("squadron-threads.json")
    call = ExpectedCall(threads_argv(PAGE_SIZE), result(recorded))
    host = GitHubHost(ReplayingCommandRunner([call]), PAGE_SIZE)
    threads = host.read_review_threads(RECORDED_CALL_REF)
    ref = PullRequestRef("github.com", "example-owner", "example-repo-1", 20)

    selection = select_findings(
        threads,
        ["github-actions"],
        Participants("github.com", "example-owner", "example-owner"),
        ref,
    )

    assert selection.excluded == ()
    assert [f.from_squadron for f in selection.findings] == [False, True, True]
    assert [f.answered for f in selection.findings] == [False, True, False]


# A shared instance: the agent writes as one account and the pull request is
# another person's (slice 110 design, D4).
WRITER = "the-agent"
OWNER = "the-owner"
SHARED = Participants("github.com", WRITER, OWNER)


def shared_finding(*authors: str | None) -> Finding:
    replies = [comment(author) for author in authors]
    (finding,) = select_findings(
        [thread(comment(REVIEWER), *replies)], REVIEWERS, SHARED, REF
    ).findings
    return finding


@pytest.mark.parametrize(
    ("last", "answered"),
    [(OWNER, True), (WRITER, True), ("a-third-person", False), (None, False)],
)
def test_who_answers_a_finding_on_another_persons_pull_request(
    last: str | None, answered: bool
) -> None:
    assert shared_finding(last).answered is answered


def test_only_reviewers_writer_and_owner_are_trusted() -> None:
    finding = shared_finding(WRITER, OWNER, "a-third-person")

    assert [c.trusted for c in finding.comments] == [True, True, True, False]


@pytest.mark.parametrize("author", [WRITER, OWNER])
def test_a_participants_thread_counts_only_with_squadrons_marker(author: str) -> None:
    marked, unmarked = thread(comment(author, MARKER)), thread(comment(author))
    reviewers = [REVIEWER, author]

    selection = select_findings([marked, unmarked], reviewers, SHARED, REF)

    (finding,) = selection.findings
    assert finding.from_squadron
    assert selection.excluded == (unmarked,)
