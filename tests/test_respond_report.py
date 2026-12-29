from dataclasses import replace

import pytest

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import (
    AgentPrResponderError,
    ChecksFailedError,
    FindingError,
    HostWriteError,
    OwnReviewError,
    PushFailedError,
    WorkerError,
)
from agent_pr_responder.host.port import SubmittedReview
from agent_pr_responder.respond_report import render_respond_report
from agent_pr_responder.round import (
    CommandOutcome,
    CommandStep,
    PreparedRound,
    ReviewRequestDecision,
    RoundRun,
    WorkerCallReason,
    WriteKind,
    WrittenRound,
)
from agent_pr_responder.round.review_request import ReviewRequestReason
from agent_pr_responder.round_record import (
    SCHEMA_VERSION,
    Round,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
)
from agent_pr_responder.workspace import Change
from tests.support.dry_rounds import (
    CHANGE,
    CHECK,
    ESC,
    REVIEW,
    SETUP,
    answer,
    outcome,
    prepared,
    round_run,
)
from tests.support.findings import CREATED_AT
from tests.support.round_setup import repository


def render(
    section: RepositoryConfig,
    round_: PreparedRound | None,
    setup: CommandOutcome | None = None,
) -> str:
    return render_respond_report(round_run(section, round_, setup))


def line(report: str, label: str) -> str:
    (found,) = [text for text in report.splitlines() if text.startswith(label)]
    return found


def test_nothing_to_answer() -> None:
    report = render(repository(), None)
    assert line(report, "Findings") == "Findings      nothing to answer"
    assert report.rstrip().endswith("Would do      nothing: no review to record")


def test_header_lines() -> None:
    report = render(repository(), prepared(the_answer=answer("rejected")))
    assert line(report, "Pull request").endswith("(open)")
    assert line(report, "Head") == "Head          branch @ abc123"
    assert line(report, "Operator") == "Operator      operator on github.com"
    assert "1 of 2   (dry run" in line(report, "Round")
    assert line(report, "Findings") == "Findings      2 to answer, 0 already answered"


def test_full_report_with_a_fix() -> None:
    section = repository(setup=SETUP, own_review=REVIEW, checks=[CHECK])
    outcomes = (
        outcome(REVIEW, CommandStep.OWN_REVIEW, 2),
        outcome(CHECK, CommandStep.CHECK, 1),
        outcome(CHECK, CommandStep.CHECK, 0, attempt=2),
    )
    calls = (
        WorkerCallReason.ANSWER,
        WorkerCallReason.AFTER_OWN_REVIEW,
        WorkerCallReason.AFTER_FAILED_CHECKS,
    )
    report = render(
        section,
        prepared(outcomes, calls, answer("fixed", "needs_person"), CHANGE),
        outcome(SETUP, CommandStep.SETUP),
    )
    assert line(report, "Setup") == "Setup         uv sync: passed"
    assert line(report, "Worker") == (
        "Worker        3 calls (answer, after own review, after failed checks)"
    )
    assert line(report, "Own review") == "Own review    sq review: exit 2"
    assert line(report, "Checks") == (
        "Checks        uv run pytest: failed (exit 1), then passed"
    )
    assert "[1] T1  calc.py:4  fixed" in report
    assert "[2] T2  b.py  needs a person" in report
    assert "    https://github.com/o/n/pull/1#T1" in report
    assert "        Done." in report
    assert "Change        1 file changed, 1 insertion(+), 1 deletion(-)" in report
    assert "+new" in report
    assert report.rstrip().endswith(
        "Would do\n"
        "  write the round record: round 1, started\n"
        "  commit, and push to branch without force\n"
        "  reply on 2 threads and resolve 1\n"
        "  write the round record: handed to a person"
    )


def test_no_change_has_no_commit_line_and_finishes() -> None:
    outcomes = (outcome(["true"], CommandStep.CHECK),)
    report = render(repository(), prepared(outcomes, the_answer=answer("rejected")))
    assert "Change        none" in report
    assert "commit" not in report
    assert report.rstrip().endswith("write the round record: finished")


@pytest.mark.parametrize(
    ("section", "setup", "expected"),
    [
        (repository(setup=SETUP), outcome(SETUP, CommandStep.SETUP), "uv sync: passed"),
        (repository(setup=None), None, "none configured"),
        (repository(setup=SETUP), None, "not reached"),
        (
            repository(setup=SETUP),
            outcome(SETUP, CommandStep.SETUP, None, "timed out"),
            "uv sync: timed out",
        ),
    ],
)
def test_setup_line_states(
    section: RepositoryConfig, setup: CommandOutcome | None, expected: str
) -> None:
    report = render(section, prepared(the_answer=answer("rejected")), setup)
    assert line(report, "Setup") == f"Setup         {expected}"


OWN_REVIEW_CASES: list[tuple[RepositoryConfig, PreparedRound, str]] = [
    (
        repository(own_review=REVIEW),
        prepared((outcome(REVIEW, CommandStep.OWN_REVIEW, 0),), change=CHANGE),
        "sq review: exit 0",
    ),
    (repository(own_review=None), prepared(), "none configured"),
    (
        repository(own_review=REVIEW),
        prepared((outcome(["true"], CommandStep.CHECK),)),
        "not run (no change)",
    ),
    (
        repository(own_review=REVIEW),
        prepared(calls=(WorkerCallReason.ANSWER,), failure=WorkerError("model down")),
        "not reached",
    ),
    (
        repository(own_review=REVIEW),
        prepared(
            (outcome(REVIEW, CommandStep.OWN_REVIEW, None, "cannot start sq"),),
            failure=OwnReviewError("own review failed"),
        ),
        "sq review: cannot start sq",
    ),
]


@pytest.mark.parametrize(("section", "round_", "expected"), OWN_REVIEW_CASES)
def test_own_review_line_states(
    section: RepositoryConfig, round_: PreparedRound, expected: str
) -> None:
    assert line(render(section, round_), "Own review") == f"Own review    {expected}"


@pytest.mark.parametrize(
    ("outcomes", "expected"),
    [
        ((outcome(CHECK, CommandStep.CHECK),), "uv run pytest: passed"),
        ((), "uv run pytest: not reached"),
        (
            (outcome(CHECK, CommandStep.CHECK, None, "timed out after 60 seconds"),),
            "uv run pytest: timed out after 60 seconds",
        ),
        (
            (
                outcome(CHECK, CommandStep.CHECK, 1),
                outcome(CHECK, CommandStep.CHECK, 1, attempt=2),
            ),
            "uv run pytest: failed (exit 1), then failed (exit 1)",
        ),
    ],
)
def test_check_line_states(outcomes: tuple[CommandOutcome, ...], expected: str) -> None:
    report = render(repository(checks=[CHECK]), prepared(outcomes))
    assert line(report, "Checks") == f"Checks        {expected}"


def test_second_check_is_on_its_own_line() -> None:
    section = repository(checks=[CHECK, ["ruff"]])
    report = render(section, prepared((outcome(CHECK, CommandStep.CHECK),)))
    assert "              ruff: not reached" in report.splitlines()


def test_failure_after_the_worker_started() -> None:
    section = repository(own_review=REVIEW, checks=[CHECK, ["ruff"]])
    failure = ChecksFailedError("check `ruff` changed the clone: config")
    outcomes = (outcome(CHECK, CommandStep.CHECK),)
    report = render(
        section,
        prepared(
            outcomes,
            the_answer=answer("rejected"),
            failure=failure,
            worktree_read=False,
        ),
    )
    assert line(report, "Own review") == "Own review    not run (no change)"
    assert "              ruff: not reached" in report.splitlines()
    assert "[1] T1  calc.py:4  rejected" in report
    assert "Change        not read" in report
    assert report.rstrip().endswith(
        "Would do      write the round record: handed to a person "
        "(check `ruff` changed the clone: config)"
    )


def test_failure_with_an_unchanged_worktree_says_none() -> None:
    failure = ChecksFailedError("checks failed twice: `false`")
    report = render(
        repository(), prepared(the_answer=answer("rejected"), failure=failure)
    )
    assert line(report, "Change") == "Change        none"


def test_notes_are_printed() -> None:
    report = render(
        repository(), prepared(the_answer=answer("rejected"), notes=("dropped one",))
    )
    assert line(report, "Note") == "Note          dropped one"


def test_reply_and_diff_with_esc_are_escaped() -> None:
    change = Change(stat=" 1 file changed\n", diff=f"+evil {ESC}[2J\n", tree="f" * 40)
    the_answer = answer("fixed", reply=f"Fixed {ESC}]0;title{ESC}\\ ok")
    report = render(repository(), prepared(the_answer=the_answer, change=change))
    assert ESC not in report
    assert "evil" in report and "Fixed" in report


PUSHED = "a" * 40
RECORD_URL = "https://github.com/o/n/pull/1#issuecomment-1"
REQUESTED = ReviewRequestDecision("second-reader", ReviewRequestReason.BY_DEFAULT)
NOT_REQUESTED = ReviewRequestDecision(None, ReviewRequestReason.NOTHING_PUSHED)


def real_run(
    written: WrittenRound, failure: AgentPrResponderError | None = None
) -> str:
    round_ = prepared(the_answer=answer(), change=CHANGE)
    run = round_run(repository(), round_)
    return render_respond_report(replace(run, written=written, failure=failure))


def test_did_lists_every_write_in_order() -> None:
    written = WrittenRound(
        writes=[
            WriteKind.ROUND_STARTED,
            WriteKind.PUSH,
            WriteKind.REPLIES,
            WriteKind.REVIEW_DECISION,
            WriteKind.HANDED_TO_PERSON,
        ],
        commit=PUSHED,
        replied=3,
        resolved=2,
        review_request=REQUESTED,
        hand_off_reason="1 of 3 findings needs a person",
        record_url=RECORD_URL,
    )
    report = real_run(written)
    assert line(report, "Round  ") == "Round         1 of 2"
    assert "Would do" not in report
    assert report.endswith(
        "Did\n"
        "  wrote the round record: round 1, started\n"
        f"  committed {PUSHED}, and pushed to branch without force\n"
        "  replied on 3 threads and resolved 2\n"
        "  requested a review from second-reader\n"
        "  wrote the round record: handed to a person "
        "(1 of 3 findings needs a person)\n"
        f"Round record  {RECORD_URL}\n"
    )


def test_did_finished_with_no_review_requested() -> None:
    written = WrittenRound(
        writes=[
            WriteKind.REPLIES,
            WriteKind.REVIEW_DECISION,
            WriteKind.ROUND_FINISHED,
        ],
        replied=1,
        resolved=1,
        review_request=NOT_REQUESTED,
    )
    report = real_run(written)
    assert report.endswith(
        "  replied on 1 thread and resolved 1\n"
        f"  review not requested: {ReviewRequestReason.NOTHING_PUSHED.value}\n"
        "  wrote the round record: finished\n"
    )
    assert "Round record" not in report


@pytest.mark.parametrize(
    ("decision", "expected"),
    [
        (REQUESTED, "request a review from second-reader"),
        (
            NOT_REQUESTED,
            f"review not requested: {ReviewRequestReason.NOTHING_PUSHED.value}",
        ),
    ],
)
def test_would_do_review_line(decision: ReviewRequestDecision, expected: str) -> None:
    run = round_run(repository(), prepared(the_answer=answer("rejected")))
    report = render_respond_report(replace(run, review_request=decision))
    assert report.endswith(f"  {expected}\n  write the round record: finished\n")


def test_failure_after_the_started_record() -> None:
    written = WrittenRound(
        writes=[WriteKind.ROUND_STARTED, WriteKind.HANDED_TO_PERSON],
        hand_off_reason="the push failed",
        record_url=RECORD_URL,
    )
    report = real_run(written, PushFailedError("the push failed"))
    assert report.endswith(
        "Did\n"
        "  wrote the round record: round 1, started\n"
        "  wrote the round record: handed to a person (the push failed)\n"
        f"Round record  {RECORD_URL}\n"
    )


def test_hand_off_that_could_not_be_written() -> None:
    written = WrittenRound(
        writes=[WriteKind.ROUND_STARTED],
        record_error=HostWriteError(f"no {ESC} write\nsecond line"),
    )
    report = real_run(written, PushFailedError("the push failed"))
    assert report.endswith(
        "  wrote the round record: round 1, started\n"
        "  could not write the round record: no \\x1b write\n"
    )
    assert "handed to a person" not in report


def test_reason_and_reviewer_are_escaped() -> None:
    written = WrittenRound(
        writes=[WriteKind.REVIEW_DECISION, WriteKind.HANDED_TO_PERSON],
        review_request=ReviewRequestDecision(
            f"who{ESC}", ReviewRequestReason.BY_DEFAULT
        ),
        hand_off_reason=f"why{ESC}",
    )
    report = real_run(written)
    assert ESC not in report
    assert "requested a review from who\\x1b" in report
    assert "handed to a person (why\\x1b)" in report


def recorded(state_: RoundState, review_id: str | None = None) -> RoundRecordLookup:
    round_ = Round(
        number=1,
        state=state_,
        review_id=review_id,
        head_before="h",
        started_at=CREATED_AT,
    )
    record = RoundRecord(schema_version=SCHEMA_VERSION, rounds=[round_])
    return RoundRecordLookup(record, None, 0, None)


def short_run(
    lookup: RoundRecordLookup,
    review_id: str | None,
    *,
    findings_read: bool = True,
) -> RoundRun:
    """A run that ended before a worktree was opened."""
    run = round_run(repository(), None)
    assert run.selection is not None
    review = None
    if review_id is not None:
        review = SubmittedReview(review_id, "reviewer", CREATED_AT)
    return replace(
        run,
        context=replace(run.context, round_record=lookup),
        selection=run.selection if findings_read else None,
        review=review,
    )


NOTHING_TO_RECORD = ("nothing: no review to record", "nothing: no review to record")
# Each run's line as a real run says it, then as a dry run says it.
SHORT_RUNS: list[tuple[str, RoundRun, tuple[str, str], str, str]] = [
    (
        "crashed",
        short_run(recorded(RoundState.STARTED), None, findings_read=False),
        (
            "closed round 1: handed to a person (crashed)",
            "close round 1: handed to a person (crashed)",
        ),
        "1 of 2",
        "not read",
    ),
    (
        "newer review",
        short_run(recorded(RoundState.FINISHED, "PRR_1"), "PRR_2"),
        (
            "wrote the round record: round 2, finished, nothing to answer",
            "write the round record: round 2, finished, nothing to answer",
        ),
        "2 of 2",
        "nothing to answer",
    ),
    (
        "review already recorded",
        short_run(recorded(RoundState.FINISHED, "PRR_1"), "PRR_1"),
        NOTHING_TO_RECORD,
        "2 of 2",
        "nothing to answer",
    ),
    (
        "no review",
        short_run(RoundRecordLookup(None, None, 0, None), None),
        NOTHING_TO_RECORD,
        "1 of 2",
        "nothing to answer",
    ),
]


@pytest.mark.parametrize("dry_run", [True, False], ids=["dry", "real"])
@pytest.mark.parametrize(
    ("run", "expected", "round_line", "findings"),
    [(run, *rest) for _, run, *rest in SHORT_RUNS],
    ids=[name for name, *_ in SHORT_RUNS],
)
def test_short_runs(
    run: RoundRun,
    expected: tuple[str, str],
    round_line: str,
    findings: str,
    dry_run: bool,
) -> None:
    written = None if dry_run else WrittenRound()
    report = render_respond_report(replace(run, written=written))
    heading = "Would do      " if dry_run else "Did           "
    did, would_do = expected
    assert report.endswith(f"\n\n{heading}{would_do if dry_run else did}\n")
    assert line(report, "Round  ").startswith(f"Round         {round_line}")
    assert line(report, "Findings") == f"Findings      {findings}"
    assert "Setup" not in report


def test_failure_before_the_findings_is_not_a_crashed_round() -> None:
    run = short_run(
        recorded(RoundState.FINISHED, "PRR_1"), "PRR_2", findings_read=False
    )
    written = WrittenRound(
        writes=[WriteKind.HANDED_TO_PERSON], hand_off_reason="too many comments"
    )
    failure = FindingError("too many comments")
    report = render_respond_report(replace(run, written=written, failure=failure))
    assert "crashed" not in report
    assert line(report, "Round  ") == "Round         2 of 2"
    assert report.endswith(
        "Did\n  wrote the round record: handed to a person (too many comments)\n"
    )
