from dataclasses import replace
from datetime import UTC, datetime

from agent_pr_responder.errors import RoundRecordError
from agent_pr_responder.findings import select_findings
from agent_pr_responder.findings_report import render_findings_report
from agent_pr_responder.host.port import (
    PullRequest,
    PullRequestState,
    RepositoryPermission,
    ReviewThread,
    ThreadComment,
)
from agent_pr_responder.participants import Participants
from agent_pr_responder.review_state import ReviewState
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import (
    Round,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
    Verdict,
)
from agent_pr_responder.squadron_marker import pull_request_key
from agent_pr_responder.target import PullRequestRef
from tests.support.config_text import repository_config

REF = PullRequestRef("github.com", "cli", "cli", 15081)
REVIEWER = "copilot-pull-request-reviewer"
PARTICIPANTS = Participants("github.com", "operator-login", "operator-login")
CREATED = datetime(2026, 11, 17, 17, 25, 16, tzinfo=UTC)
NO_RECORD = RoundRecordLookup(record=None, error=None, ignored_count=0, comment=None)


def comment(author: str | None, body: str) -> ThreadComment:
    return ThreadComment(author, body, CREATED, f"https://x/{body[:3]}")


def thread(
    thread_id: str,
    *comments: ThreadComment,
    line: int | None = 1,
    outdated: bool = False,
) -> ReviewThread:
    return ReviewThread(
        thread_id, False, outdated, f"{thread_id}.go", line, comments, False
    )


def state(
    threads: list[ReviewThread],
    lookup: RoundRecordLookup = NO_RECORD,
    author: str | None = "babakks",
    participants: Participants = PARTICIPANTS,
) -> ReviewState:
    context = RoundContext(
        ref=REF,
        repository=repository_config([REVIEWER]),
        participants=participants,
        pull_request=PullRequest(
            REF,
            "https://github.com/cli/cli/pull/15081",
            "Title",
            PullRequestState.OPEN,
            author,
            "branch",
            "abc123",
            False,
            RepositoryPermission.WRITE,
            "PR_node_id",
            "main",
            False,
        ),
        round_record=lookup,
    )
    return ReviewState(
        context, select_findings(threads, [REVIEWER], participants, REF), (REVIEWER,)
    )


def test_escapes_control_characters_and_crlf() -> None:
    text = render_findings_report(
        state(
            [
                thread("T1", comment(REVIEWER, "esc \x1b[31mred")),
                thread("T2", comment(REVIEWER, "bidi \u202eevil")),
                thread("T3", comment(REVIEWER, "one\r\ntwo")),
            ]
        )
    )
    assert "\x1b" not in text and "\u202e" not in text and "\r" not in text
    assert "esc \\x1b[31mred" in text
    assert "bidi \\u202eevil" in text
    assert "        one\n        two" in text


def test_ignored_line_only_when_count_not_zero() -> None:
    one = RoundRecordLookup(record=None, error=None, ignored_count=1, comment=None)
    assert "Ignored       1 round-record comment by another author" in (
        render_findings_report(state([], one))
    )
    assert "Ignored" not in render_findings_report(state([]))


def test_round_record_error_line() -> None:
    error = RoundRecordError("round record https://x is not valid")
    lookup = RoundRecordLookup(record=None, error=error, ignored_count=0, comment=None)
    text = render_findings_report(state([], lookup))
    assert "Round record  error: round record https://x is not valid" in text


def test_round_record_one_line_per_round() -> None:
    record = RoundRecord(
        schema_version=1,
        rounds=[
            Round(
                number=1,
                state=RoundState.FINISHED,
                review_id="PRR_1",
                head_before="aaa",
                head_after="bbb",
                verdicts={"T1": Verdict.FIXED},
                started_at=CREATED,
            ),
            Round(
                number=2,
                state=RoundState.HANDED_TO_PERSON,
                head_before="bbb",
                reason="stuck",
                started_at=CREATED,
            ),
        ],
    )
    lookup = RoundRecordLookup(record=record, error=None, ignored_count=0, comment=None)
    lines = render_findings_report(state([], lookup)).splitlines()
    first = next(i for i, line in enumerate(lines) if line.startswith("Round record"))
    assert "round 1  finished  review PRR_1  head aaa -> bbb  fixed 1" in lines[first]
    assert lines[first + 1].startswith(" " * 14 + "round 2  handed_to_person")
    assert "reason: stuck" in lines[first + 1]


def test_deleted_users_and_line_less_finding() -> None:
    text = render_findings_report(
        state(
            [
                thread(
                    "T1", comment(REVIEWER, "first"), comment(None, "gone"), line=None
                ),
                thread("T2", comment(None, "excluded")),
            ],
            author=None,
        )
    )
    assert "Author        (deleted user)  (not the operator)" in text
    assert "    (deleted user)  2026-11-17T17:25:16Z" in text
    assert "started by: (deleted user)" in text
    assert "T1.go\n" in text and "T1.go:" not in text


def test_marks_bodies_and_left_out() -> None:
    text = render_findings_report(
        state(
            [
                thread("OUT", comment(REVIEWER, "outdated body"), outdated=True),
                thread(
                    "ANS", comment(REVIEWER, "asked"), comment("operator-login", "done")
                ),
                thread(
                    "UNT", comment(REVIEWER, "trusted"), comment("rando", "untrusted")
                ),
                thread("EXC", comment("stranger", "hidden excluded body")),
            ]
        )
    )
    findings = text.split("\n\n")
    out = next(s for s in findings if "OUT" in s.splitlines()[0])
    ans = next(s for s in findings if "ANS" in s.splitlines()[0])
    unt = next(s for s in findings if "UNT" in s.splitlines()[0])
    assert "[outdated]" in out.splitlines()[0]
    assert "[answered by the operator]" in ans.splitlines()[0]
    assert "rando  2026-11-17T17:25:16Z  [not given to the worker]" in unt
    for body in ["outdated body", "asked", "done", "trusted", "untrusted"]:
        assert body in text
    assert "Findings: 3" in text
    assert "Left out: 1 unresolved thread started by: stranger" in text
    assert "hidden excluded body" not in text


def test_summary_names_nobody_with_no_reviewers() -> None:
    empty = state([])

    text = render_findings_report(replace(empty, reviewers=()))

    assert "started by: nobody" in text


def test_squadron_findings_are_marked_and_the_operator_named() -> None:
    marker = f"<!-- squadron-finding: {pull_request_key(REF)} sha=abc id=1 -->"
    text = render_findings_report(
        state(
            [
                thread("T1", comment(PARTICIPANTS.writer, marker)),
                thread("T2", comment(REVIEWER, "body")),
            ]
        )
    )

    headings = {line.split()[1]: line for line in text.splitlines() if line[:1] == "["}
    assert "[squadron]" in headings["T1"]
    assert "[squadron]" not in headings["T2"]
    assert f"; Squadron threads by {PARTICIPANTS.writer})" in text


def test_an_apps_report_names_the_app_and_the_owner() -> None:
    participants = Participants("github.com", "the-app", "babakks", writer_is_app=True)
    answered = thread("ANS", comment(REVIEWER, "asked"), comment("babakks", "done"))
    text = render_findings_report(state([answered], participants=participants))

    assert "Author        babakks\n" in text
    assert "Writes as     the-app on github.com\nOn behalf of  babakks\n" in text
    assert "Squadron threads by the-app or babakks)" in text
    assert "[answered by the-app or babakks]" in text
    assert "perator" not in text
