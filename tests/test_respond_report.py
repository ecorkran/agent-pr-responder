import pytest

from review_agent.config import RepositoryConfig
from review_agent.errors import (
    ChecksFailedError,
    OwnReviewError,
    WorkerError,
)
from review_agent.findings import FindingSelection
from review_agent.host.port import Operator
from review_agent.respond_report import render_respond_report
from review_agent.review_state import ReviewState
from review_agent.round import (
    CommandOutcome,
    CommandStep,
    DryRound,
    PreparedRound,
    RoundFailure,
    WorkerCallReason,
)
from review_agent.round_record import RoundRecordLookup
from review_agent.worker import WorkerAnswer
from review_agent.workspace import Change
from tests.support.findings import finding
from tests.support.round_setup import repository
from tests.support.workspace_setup import REF, pull_request

FINDINGS = (finding("T1", line=4), finding("T2", path="b.py", line=None))
ESC = "\x1b"
CHECK = ["uv", "run", "pytest"]
SETUP = ["uv", "sync"]
REVIEW = ["sq", "review"]


def state(section: RepositoryConfig) -> ReviewState:
    return ReviewState(
        ref=REF,
        repository=section,
        operator=Operator("github.com", "operator"),
        pull_request=pull_request("abc123"),
        round_record=RoundRecordLookup(None, None, 0),
        selection=FindingSelection(FINDINGS, ()),
    )


def outcome(
    command: list[str],
    step: CommandStep,
    exit_code: int | None = 0,
    problem: str | None = None,
    attempt: int = 1,
) -> CommandOutcome:
    return CommandOutcome(tuple(command), step, attempt, exit_code, problem, "out")


def answer(
    t1: str = "fixed", t2: str = "rejected", reply: str = "Done."
) -> WorkerAnswer:
    return WorkerAnswer.model_validate(
        {
            "findings": {
                "T1": {"verdict": t1, "reply": reply},
                "T2": {"verdict": t2, "reply": "No."},
            }
        }
    )


CHANGE = Change(
    stat=" file.txt | 2 +-\n 1 file changed, 1 insertion(+), 1 deletion(-)\n",
    diff="diff --git a/file.txt b/file.txt\n-old\n+new\n",
)


def prepared(
    outcomes: tuple[CommandOutcome, ...] = (),
    calls: tuple[WorkerCallReason, ...] = (WorkerCallReason.ANSWER,),
    the_answer: WorkerAnswer | None = None,
    change: Change | None = None,
    failure: RoundFailure | None = None,
    notes: tuple[str, ...] = (),
) -> PreparedRound:
    return PreparedRound(
        answer=the_answer,
        changed=change is not None,
        change=change,
        outcomes=outcomes,
        worker_calls=calls,
        notes=notes,
        failure=failure,
    )


def render(
    section: RepositoryConfig,
    round_: PreparedRound | None,
    setup: CommandOutcome | None = None,
) -> str:
    findings = FINDINGS if round_ is not None else ()
    return render_respond_report(DryRound(state(section), findings, setup, round_))


def line(report: str, label: str) -> str:
    (found,) = [text for text in report.splitlines() if text.startswith(label)]
    return found


def test_nothing_to_answer() -> None:
    report = render(repository(), None)
    assert line(report, "Findings") == "Findings      nothing to answer"
    assert report.rstrip().endswith(
        "Would do      write the round record: finished, nothing to do"
    )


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
        section, prepared(outcomes, the_answer=answer("rejected"), failure=failure)
    )
    assert line(report, "Own review") == "Own review    not run (no change)"
    assert "              ruff: not reached" in report.splitlines()
    assert "[1] T1  calc.py:4  rejected" in report
    assert "Change        not read" in report
    assert report.rstrip().endswith(
        "Would do      write the round record: handed to a person "
        "(check `ruff` changed the clone: config)"
    )


def test_notes_are_printed() -> None:
    report = render(
        repository(), prepared(the_answer=answer("rejected"), notes=("dropped one",))
    )
    assert line(report, "Note") == "Note          dropped one"


def test_reply_and_diff_with_esc_are_escaped() -> None:
    change = Change(stat=" 1 file changed\n", diff=f"+evil {ESC}[2J\n")
    the_answer = answer("fixed", reply=f"Fixed {ESC}]0;title{ESC}\\ ok")
    report = render(repository(), prepared(the_answer=the_answer, change=change))
    assert ESC not in report
    assert "evil" in report and "Fixed" in report
