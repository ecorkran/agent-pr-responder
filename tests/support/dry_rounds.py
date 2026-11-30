"""Round runs built by hand, for the report and command tests."""

from __future__ import annotations

from review_agent.config import RepositoryConfig
from review_agent.findings import FindingSelection
from review_agent.host.port import Operator
from review_agent.review_state import ReviewState
from review_agent.round import (
    CommandOutcome,
    CommandStep,
    PreparedRound,
    RoundFailure,
    RoundRun,
    WorkerCallReason,
)
from review_agent.round_context import RoundContext
from review_agent.round_record import RoundRecordLookup
from review_agent.worker import WorkerAnswer
from review_agent.workspace import Change
from tests.support.findings import finding
from tests.support.workspace_setup import REF, pull_request

FINDINGS = (finding("T1", line=4), finding("T2", path="b.py", line=None))
ESC = "\x1b"
CHECK = ["uv", "run", "pytest"]
SETUP = ["uv", "sync"]
REVIEW = ["sq", "review"]


def state(section: RepositoryConfig) -> ReviewState:
    context = RoundContext(
        ref=REF,
        repository=section,
        operator=Operator("github.com", "operator"),
        pull_request=pull_request("abc123"),
        round_record=RoundRecordLookup(None, None, 0, None),
    )
    return ReviewState(context, FindingSelection(FINDINGS, ()))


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
    tree="f" * 40,
)


def prepared(
    outcomes: tuple[CommandOutcome, ...] = (),
    calls: tuple[WorkerCallReason, ...] = (WorkerCallReason.ANSWER,),
    the_answer: WorkerAnswer | None = None,
    change: Change | None = None,
    failure: RoundFailure | None = None,
    notes: tuple[str, ...] = (),
    worktree_read: bool = True,
) -> PreparedRound:
    return PreparedRound(
        answer=the_answer,
        changed=(change is not None) if worktree_read else None,
        change=change,
        outcomes=outcomes,
        worker_calls=calls,
        notes=notes,
        failure=failure,
        baseline=None,
    )


def round_run(
    section: RepositoryConfig,
    round_: PreparedRound | None,
    setup: CommandOutcome | None = None,
) -> RoundRun:
    """A dry run holding `round_`, with nothing to answer when there is none."""
    read = state(section)
    return RoundRun(
        context=read.context,
        selection=read.selection,
        findings=FINDINGS if round_ is not None else (),
        review=None,
        setup=setup,
        prepared=round_,
        written=None,
        failure=None,
        review_request=None,
    )
