"""`run_round` as the watcher calls it, and the head a crashed round keeps."""

from datetime import timedelta
from pathlib import Path

import pytest

from review_agent.errors import RoundRefusedError
from review_agent.round import CRASHED_ROUND_REASON
from review_agent.round_record import OutcomeResult, Round, RoundState
from tests.support.end_rounds import outcome
from tests.support.round_helpers import NOW
from tests.support.run_stage import RunStage, recorded_round, run_stage

OLD = NOW - timedelta(hours=5)


def handed_off_stage(tmp_path: Path) -> RunStage:
    """A hand-off recorded, then a newer review with one finding."""
    stage = run_stage(tmp_path)
    stage.seed(
        recorded_round(1, RoundState.HANDED_TO_PERSON, review_id="PRR_0"),
    )
    stage.review()
    stage.answers(T1="rejected")
    return stage


def test_unattended_run_after_a_hand_off_writes_nothing(tmp_path: Path) -> None:
    stage = handed_off_stage(tmp_path)
    with pytest.raises(RoundRefusedError, match="round 1 was handed to a person"):
        stage.run(unattended=True)
    assert stage.host.writes() == []
    assert stage.worker.prompts == []


def test_attended_run_after_a_hand_off_starts_the_round(tmp_path: Path) -> None:
    stage = handed_off_stage(tmp_path)
    run = stage.run()
    assert run.failure is None
    assert [r.state for r in stage.rounds()] == [
        RoundState.HANDED_TO_PERSON,
        RoundState.FINISHED,
    ]


def test_unattended_run_closes_a_crashed_round(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    stage.seed(recorded_round(1, RoundState.STARTED, OLD))
    stage.run(unattended=True)
    (closed,) = stage.rounds()
    assert closed.state is RoundState.HANDED_TO_PERSON
    assert closed.reason == CRASHED_ROUND_REASON


def test_crashed_round_is_closed_with_the_head_it_left(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    # `recorded_round` starts at head `h`, which the pull request has left.
    stage.seed(recorded_round(1, RoundState.STARTED, OLD))
    stage.run()
    (closed,) = stage.rounds()
    assert closed.head_before == "h"
    assert closed.head_after == stage.local.head


def test_crashed_round_at_an_unmoved_head_gets_no_head_after(tmp_path: Path) -> None:
    stage = run_stage(tmp_path)
    crashed = recorded_round(1, RoundState.STARTED, OLD)
    stage.seed(crashed.model_copy(update={"head_before": stage.local.head}))
    stage.run()
    (closed,) = stage.rounds()
    assert closed.state is RoundState.HANDED_TO_PERSON
    assert closed.head_after is None


def ended_round(number: int) -> Round:
    """A finished round the end rule ended as ready."""
    return recorded_round(number, RoundState.FINISHED).model_copy(
        update={"outcome": outcome(OutcomeResult.READY)}
    )


def ended_stage(tmp_path: Path, *rounds: Round) -> RunStage:
    """A record with `rounds`, then a newer review with one finding."""
    stage = run_stage(tmp_path)
    stage.seed(*rounds)
    stage.review()
    stage.answers(T1="rejected")
    return stage


def test_unattended_run_after_an_outcome_writes_nothing(tmp_path: Path) -> None:
    stage = ended_stage(tmp_path, ended_round(1))
    with pytest.raises(RoundRefusedError, match="the pull request ended: ready"):
        stage.run(unattended=True)
    assert stage.host.writes() == []
    assert stage.worker.prompts == []


def test_attended_run_after_an_outcome_starts_a_round_without_one(
    tmp_path: Path,
) -> None:
    stage = ended_stage(tmp_path, ended_round(1))
    stage.run()
    first, second = stage.rounds()
    assert first.outcome is not None
    assert second.outcome is None


def test_attended_run_after_an_outcome_at_the_limit_is_refused(tmp_path: Path) -> None:
    stage = ended_stage(tmp_path, ended_round(1), ended_round(2))
    with pytest.raises(RoundRefusedError, match="the limit is 2"):
        stage.run()
    assert stage.host.writes() == []
    assert [r.outcome is not None for r in stage.rounds()] == [True, True]
