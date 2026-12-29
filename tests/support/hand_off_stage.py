"""A stage with findings to answer, and what its record and writes hold."""

from __future__ import annotations

from datetime import timedelta
from pathlib import Path

from agent_pr_responder.round_record import Round, RoundState
from tests.support.recording_host import HostMethod
from tests.support.round_helpers import NOW
from tests.support.run_stage import REVIEW_ID, RunStage, run_stage

SECOND_READER = 'request_review_from = "second-reader"\n'


AFTER_AGE = NOW + timedelta(hours=5)


def stage_with_findings(tmp_path: Path, keys: str = "", **verdicts: str) -> RunStage:
    stage = run_stage(tmp_path, keys=keys)
    stage.review()
    stage.answers(**(verdicts or {"T1": "fixed"}))
    return stage


def handed_off(stage: RunStage) -> Round:
    """The record's only round, which was handed to a person."""
    (only,) = stage.rounds()
    assert only.state is RoundState.HANDED_TO_PERSON
    assert only.review_id == REVIEW_ID
    assert only.review_submitted_at == stage.host.reviews[0].submitted_at
    return only


def replied(stage: RunStage) -> list[object]:
    return [
        call.arguments[0]
        for call in stage.host.writes()
        if call.method is HostMethod.REPLY_TO_THREAD
    ]
