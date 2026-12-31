"""Counting the jobs of a day (slice 110 design, D9)."""

from __future__ import annotations

import json
from datetime import timedelta
from functools import partial
from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkLimitError
from agent_pr_responder.work_limit import (
    STARTS_FILE,
    CountingWorker,
    JobKind,
    WorkStarts,
)
from tests.support.round_helpers import NOW, open_thread
from tests.support.run_stage import RUN_URL, RunStage, run_stage
from tests.support.scripted_worker import Step, answer_message, write
from tests.support.watch_stage import MovableClock

REPOSITORY = "github.com/owner/name"
OTHER = "github.com/owner/other"


@pytest.fixture
def clock() -> MovableClock:
    return MovableClock()


@pytest.fixture
def starts(tmp_path: Path, clock: MovableClock) -> WorkStarts:
    return WorkStarts(tmp_path, clock.now)


def test_without_a_file_nothing_was_started(starts: WorkStarts) -> None:
    assert starts.count(REPOSITORY) == 0


def test_a_start_is_written_as_the_design_says(
    tmp_path: Path, starts: WorkStarts
) -> None:
    starts.add(REPOSITORY, "url", JobKind.ROUND)
    assert json.loads((tmp_path / STARTS_FILE).read_text("utf-8")) == [
        {
            "repository": REPOSITORY,
            "url": "url",
            "kind": "round",
            "started_at": "2026-11-30T12:00:00Z",
        }
    ]
    assert [path.name for path in tmp_path.iterdir()] == [STARTS_FILE]


def test_each_repository_has_its_count_also_after_a_restart(
    tmp_path: Path, starts: WorkStarts, clock: MovableClock
) -> None:
    starts.add(REPOSITORY, "url-1", JobKind.ROUND)
    starts.add(REPOSITORY, "url-1", JobKind.LIST)
    starts.add(OTHER, "url-2", JobKind.LIST)
    restarted = WorkStarts(tmp_path, clock.now)
    assert (restarted.count(REPOSITORY), restarted.count(OTHER)) == (2, 1)


def test_a_start_counts_for_24_hours_and_is_then_dropped(
    tmp_path: Path, starts: WorkStarts, clock: MovableClock
) -> None:
    starts.add(REPOSITORY, "first", JobKind.ROUND)
    clock.advance(timedelta(hours=24).total_seconds() - 1)
    assert starts.count(REPOSITORY) == 1
    clock.advance(1)
    assert starts.count(REPOSITORY) == 0
    starts.add(REPOSITORY, "second", JobKind.ROUND)
    assert "first" not in (tmp_path / STARTS_FILE).read_text("utf-8")


@pytest.mark.parametrize(
    "content",
    [b"not json", b"{}", b'[{"repository": "x"}]', b"\xff"],
    ids=["text", "object", "fields", "bytes"],
)
def test_a_file_that_cannot_be_read_stops_every_job(
    tmp_path: Path, starts: WorkStarts, content: bytes
) -> None:
    path = tmp_path / STARTS_FILE
    path.write_bytes(content)
    for ask in (
        partial(starts.count, REPOSITORY),
        partial(starts.add, REPOSITORY, "url", JobKind.ROUND),
    ):
        with pytest.raises(WorkLimitError, match="delete it") as caught:
            ask()
        assert str(path) in str(caught.value)
    assert path.read_bytes() == content


def test_a_kill_before_the_rename_leaves_the_old_file(
    tmp_path: Path, starts: WorkStarts, monkeypatch: pytest.MonkeyPatch
) -> None:
    starts.add(REPOSITORY, "first", JobKind.ROUND)

    def killed(self: Path, target: Path) -> Path:
        raise KeyboardInterrupt

    with monkeypatch.context() as patch:
        patch.setattr(Path, "replace", killed)
        with pytest.raises(KeyboardInterrupt):
            starts.add(REPOSITORY, "second", JobKind.ROUND)
    assert starts.count(REPOSITORY) == 1

    # The temporary file it left is replaced by the next write.
    starts.add(REPOSITORY, "third", JobKind.ROUND)
    assert starts.count(REPOSITORY) == 2
    assert [path.name for path in tmp_path.iterdir()] == [STARTS_FILE]


def counted_run(tmp_path: Path, state: Path) -> tuple[RunStage, WorkStarts]:
    """A round's stage whose worker counts in `state`."""
    stage = run_stage(tmp_path)
    stage.review()
    stage.host.threads.append(open_thread("T1"))
    return stage, WorkStarts(state, lambda: NOW)


def test_a_job_with_two_calls_is_counted_once(tmp_path: Path) -> None:
    stage, starts = counted_run(tmp_path, tmp_path)
    script = stage.worker
    script.steps += [
        Step("no answer"),
        Step(answer_message(T1=("fixed", "Done.")), write("file.txt", "two\n")),
    ]
    count = partial(starts.add, REPOSITORY, RUN_URL, JobKind.ROUND)

    run = stage.run_with(CountingWorker(script, count))

    assert run.failure is None and len(script.prompts) == 2
    assert starts.count(REPOSITORY) == 1


def test_a_job_that_calls_no_model_is_not_counted(tmp_path: Path) -> None:
    stage, starts = counted_run(tmp_path, tmp_path)
    stage.host.threads.clear()
    count = partial(starts.add, REPOSITORY, RUN_URL, JobKind.ROUND)
    assert stage.run_with(CountingWorker(stage.worker, count)).failure is None
    assert starts.count(REPOSITORY) == 0


def test_a_start_that_cannot_be_written_leaves_the_review_due(tmp_path: Path) -> None:
    stage, starts = counted_run(tmp_path, tmp_path / "missing")
    count = partial(starts.add, REPOSITORY, RUN_URL, JobKind.ROUND)
    with pytest.raises(WorkLimitError, match="cannot write"):
        stage.run_with(CountingWorker(stage.worker, count))
    assert stage.worker.prompts == []
    assert stage.host.writes() == []
