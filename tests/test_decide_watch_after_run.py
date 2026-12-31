"""After each unattended run that returns, the next decision is no round (D2)."""

from collections.abc import Callable
from datetime import timedelta
from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkerError
from agent_pr_responder.review_state import read_round_context
from agent_pr_responder.round import answered_review
from agent_pr_responder.round_record import RoundState
from agent_pr_responder.watch import WatchDecision, decide_watch
from tests.support.round_helpers import NOW
from tests.support.run_stage import (
    RUN_URL,
    RunStage,
    recorded_round,
    run_stage,
)
from tests.support.scripted_worker import Step


def crashed_round(stage: RunStage) -> None:
    started_at = NOW - timedelta(hours=5)
    stage.seed(recorded_round(1, RoundState.STARTED, started_at))
    stage.review()
    stage.answers(T1="fixed")


def nothing_to_answer(stage: RunStage) -> None:
    stage.review()


def full_round(stage: RunStage) -> None:
    stage.review()
    stage.answers(T1="fixed", T2="rejected")


def needs_person(stage: RunStage) -> None:
    stage.review()
    stage.answers(T1="needs_person")


def worker_failure(stage: RunStage) -> None:
    stage.review()
    stage.answers(T1="fixed")
    stage.worker.steps[:] = [Step(raises=WorkerError("the model gave up"))]


def decision_now(stage: RunStage) -> WatchDecision:
    """The decision on the pull request as the host holds it now."""
    context = read_round_context(RUN_URL, stage.settings, stage.host)
    reviews = stage.host.read_reviews(context.ref)
    review = answered_review(
        reviews, context.repository.reviewers, context.participants, context.ref
    )
    return decide_watch(context, review, NOW)


@pytest.mark.parametrize(
    ("prepare", "state"),
    [
        (crashed_round, RoundState.HANDED_TO_PERSON),
        (nothing_to_answer, RoundState.FINISHED),
        (full_round, RoundState.FINISHED),
        (needs_person, RoundState.HANDED_TO_PERSON),
        (worker_failure, RoundState.HANDED_TO_PERSON),
    ],
)
def test_next_decision_is_no_round(
    tmp_path: Path, prepare: Callable[[RunStage], None], state: RoundState
) -> None:
    stage = run_stage(tmp_path)
    prepare(stage)
    assert decision_now(stage).run
    run = stage.run(unattended=True)
    assert (run.failure is not None) == (prepare is worker_failure)
    assert [r.state for r in stage.rounds()] == [state]
    assert not decision_now(stage).run
