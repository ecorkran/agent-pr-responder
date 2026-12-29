"""The text `end` prints, for each decision, real and dry run."""

from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.config import MERGE_METHOD_KEY
from agent_pr_responder.end import EndDecision, EndKind, EndRun
from agent_pr_responder.end_report import render_end_report
from agent_pr_responder.host.port import ChecksState, MergeMethod
from tests.support.end_stage import EndStage, end_stage
from tests.support.run_stage import run_stage


def report(stage: EndStage, run: EndRun) -> str:
    return render_end_report(run, stage.stage.config)


def result_line(text: str) -> str:
    (line,) = [line for line in text.splitlines() if line.startswith("Result")]
    return line


def ended(
    tmp_path: Path, *, merge: bool = False, dry_run: bool = False
) -> tuple[EndStage, EndRun]:
    stage = end_stage(tmp_path, merge=merge)
    stage.seed_over()
    return stage, stage.end(dry_run=dry_run)


def test_the_report_shows_what_was_read(tmp_path: Path) -> None:
    stage, run = ended(tmp_path)
    text = report(stage, run)
    assert "Rounds        1 of 2, the last finished" in text
    assert "Threads       1 answered, 1 resolved" in text
    assert "Checks        SUCCESS" in text
    assert "Merge state   CLEAN" in text
    assert "Decision      pass: the checks passed and the merge state is clean" in text


def test_waiting_says_why_and_writes_nothing(tmp_path: Path) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    stage.readiness(checks=ChecksState.PENDING)
    text = report(stage, stage.end())
    assert result_line(text) == "Result        Waiting: the host's checks are pending"


def test_a_hand_off_says_the_reason(tmp_path: Path) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    stage.readiness(checks=ChecksState.FAILURE)
    text = report(stage, stage.end())
    assert result_line(text) == (
        "Result        Handed to a person: the host's checks failed (failure)"
    )


def test_a_merge_says_the_method(tmp_path: Path) -> None:
    stage, run = ended(tmp_path, merge=True)
    assert result_line(report(stage, run)) == "Result        Merged (squash)"


def test_ready_ends_with_the_hint_naming_everything_to_set(tmp_path: Path) -> None:
    stage, run = ended(tmp_path)
    line = result_line(report(stage, run))
    assert line.startswith("Result        Ready: the checks passed")
    for method in MergeMethod:
        assert f'"{method}"' in line
    assert MERGE_METHOD_KEY in line
    assert "[repositories." in line
    assert str(stage.stage.config) in line


@pytest.mark.parametrize("dry_run", [False, True])
def test_no_hint_where_merging_is_refused(tmp_path: Path, dry_run: bool) -> None:
    stage = EndStage(run_stage(tmp_path, keys='merge_method = "none"\n'))
    stage.readiness()
    stage.seed_over()
    text = report(stage, stage.end(dry_run=dry_run))
    expected = "Would pass: record ready" if dry_run else "Ready: "
    assert result_line(text).startswith(f"Result        {expected}")
    assert MERGE_METHOD_KEY not in text


def test_no_hint_when_merge_method_is_set(tmp_path: Path) -> None:
    stage, run = ended(tmp_path, merge=True)
    assert MERGE_METHOD_KEY not in report(stage, run)


@pytest.mark.parametrize(
    ("checks", "expected"),
    [
        (ChecksState.PENDING, "Would wait: the host's checks are pending"),
        (ChecksState.FAILURE, "Would hand to a person: the host's checks failed"),
    ],
)
def test_a_dry_run_says_what_would_be_done(
    tmp_path: Path, checks: ChecksState, expected: str
) -> None:
    stage = end_stage(tmp_path)
    stage.seed_over()
    stage.readiness(checks=checks)
    line = result_line(report(stage, stage.end(dry_run=True)))
    assert line.startswith(f"Result        {expected}")
    assert line.endswith("; nothing written")


def test_a_dry_run_pass_without_merge_method_says_it_would_record_ready(
    tmp_path: Path,
) -> None:
    stage, run = ended(tmp_path, dry_run=True)
    line = result_line(report(stage, run))
    assert line.startswith("Result        Would pass: record ready; to merge passing")
    assert MERGE_METHOD_KEY in line


def test_a_dry_run_pass_with_merge_method_says_it_would_merge(tmp_path: Path) -> None:
    stage, run = ended(tmp_path, merge=True, dry_run=True)
    assert (
        result_line(report(stage, run)) == "Result        Would pass: merge by squash"
    )


def test_a_pass_that_ended_as_a_hand_off_shows_the_outcome(tmp_path: Path) -> None:
    stage = end_stage(tmp_path, merge=True)
    stage.seed_over()
    stage.host.merge_applies = False
    line = result_line(report(stage, stage.end()))
    assert line.startswith("Result        Handed to a person: the merge was accepted")


def test_the_merging_path_says_what_it_did_not_read(tmp_path: Path) -> None:
    stage, run = ended(tmp_path)
    text = report(stage, replace(run, threads=None, readiness=None))
    assert text.count("not read (the pull request was already merging)") == 3


def test_a_control_character_in_a_reason_is_escaped(tmp_path: Path) -> None:
    stage, run = ended(tmp_path, dry_run=True)
    hostile = replace(run, decision=EndDecision(EndKind.HAND_OFF, "bad\x1b[31mred"))
    text = report(stage, hostile)
    assert "\x1b" not in text
