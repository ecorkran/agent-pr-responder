"""`Watcher.poll` applying the end rule (slice 104 design, D6)."""

import logging
from pathlib import Path
from typing import Any

import pytest

from agent_pr_responder.config import MERGE_METHOD_KEY
from agent_pr_responder.end import merge_not_confirmed_reason
from agent_pr_responder.errors import HostError
from agent_pr_responder.host.port import (
    ChecksState,
    MergeMethod,
    MergeReadiness,
    MergeState,
)
from agent_pr_responder.round import RoundRun, run_round
from agent_pr_responder.round_record import OutcomeResult
from agent_pr_responder.watch import attend_fix
from agent_pr_responder.watch import watcher as watcher_module
from tests.support.config_text import REQUIRED_KEYS
from tests.support.end_rounds import finished_round
from tests.support.host_setup import add_review, recorded_rounds, seed_record
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.watch_stage import (
    POLL_SECONDS,
    REPOSITORY_KEY,
    WatchStage,
    watch_line,
    watch_stage,
)
from tests.support.workspace_setup import REF

PENDING_LINE = "waiting: the host's checks are pending"


def ready_at(host: RecordingHost) -> str:
    """The start of the `end` line for a ready pull request."""
    return f"end: ready at {host.pull_request.head_sha}; to merge passing"


def readiness(host: RecordingHost, checks: ChecksState | None) -> None:
    """What the host reads for the pull request's head."""
    host.readiness = MergeReadiness(
        host.pull_request.head_sha, MergeState.CLEAN, checks
    )


def over_stage(tmp_path: Path) -> tuple[WatchStage, RecordingHost]:
    """A pull request whose one round pushed nothing, so its loop is over."""
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    head = host.pull_request.head_sha
    seed_record(host, finished_round(1, head_before=head, head_after=None))
    return stage, host


def set_merge_method(stage: WatchStage, value: str = "squash") -> None:
    """Add `merge_method` to the configured section."""
    text = stage.config.read_text(encoding="utf-8")
    merging = REQUIRED_KEYS + f'{MERGE_METHOD_KEY} = "{value}"\n'
    stage.config.write_text(text.replace(REQUIRED_KEYS, merging), encoding="utf-8")


def outcomes(host: RecordingHost) -> list[OutcomeResult | None]:
    return [r.outcome.result if r.outcome else None for r in recorded_rounds(host)]


def test_a_waiting_pull_request_is_printed_once_then_ends(tmp_path: Path) -> None:
    stage, host = over_stage(tmp_path)
    readiness(host, ChecksState.PENDING)
    watcher = stage.watcher()
    watcher.poll()
    stage.clock.advance(POLL_SECONDS)
    watcher.poll()
    assert stage.lines == [watch_line(host, PENDING_LINE)]
    assert outcomes(host) == [None]
    stage.clock.advance(POLL_SECONDS)
    readiness(host, ChecksState.SUCCESS)
    watcher.poll()
    waiting, ended = stage.lines
    assert waiting == watch_line(host, PENDING_LINE)
    # The time before the first double space changed with the clock.
    assert ended.split("  ", 1)[1].startswith(
        f"{host.pull_request.url}  {ready_at(host)}"
    )
    assert not any("no round" in line for line in stage.lines)
    assert len(host.writes()) == 1
    assert outcomes(host) == [OutcomeResult.READY]


def test_a_round_that_pushed_nothing_is_ended_a_poll_later(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runs: list[RoundRun] = []

    def counting(*args: Any, **kwargs: Any) -> RoundRun:
        runs.append(run_round(*args, **kwargs))
        return runs[-1]

    monkeypatch.setattr(attend_fix, "run_round", counting)
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    add_review(host)
    readiness(host, ChecksState.SUCCESS)
    watcher = stage.watcher()
    watcher.poll()
    assert len(runs) == 1
    assert not any("end:" in line for line in stage.lines)
    assert outcomes(host) == [None]
    watcher.poll()
    assert outcomes(host) == [OutcomeResult.READY]


def test_a_record_written_before_the_slice_is_ended_on_the_first_poll(
    tmp_path: Path,
) -> None:
    stage, host = over_stage(tmp_path)
    readiness(host, ChecksState.SUCCESS)
    stage.watcher().poll()
    assert outcomes(host) == [OutcomeResult.READY]


def test_a_dry_run_says_it_would_merge_and_writes_nothing(tmp_path: Path) -> None:
    stage, host = over_stage(tmp_path)
    set_merge_method(stage)
    readiness(host, ChecksState.SUCCESS)
    stage.watcher(dry_run=True).poll()
    head = host.pull_request.head_sha
    assert stage.lines == [watch_line(host, f"would end: merge (squash) at {head}")]
    assert host.writes() == []
    assert HostMethod.MERGE not in host.methods()


def test_a_ready_line_says_how_to_turn_merging_on(tmp_path: Path) -> None:
    stage, host = over_stage(tmp_path)
    readiness(host, ChecksState.SUCCESS)
    stage.watcher().poll()
    (line,) = stage.lines
    assert MERGE_METHOD_KEY in line
    for method in MergeMethod:
        assert f'"{method}"' in line
    assert f'[repositories."{REPOSITORY_KEY.lower()}"]' in line
    assert str(stage.config) in line


@pytest.mark.parametrize("dry_run", [False, True])
def test_a_ready_line_has_no_hint_where_merging_is_refused(
    tmp_path: Path, dry_run: bool
) -> None:
    stage, host = over_stage(tmp_path)
    set_merge_method(stage, "none")
    readiness(host, ChecksState.SUCCESS)
    stage.watcher(dry_run=dry_run).poll()
    label = "would end" if dry_run else "end"
    head = host.pull_request.head_sha
    assert stage.lines == [watch_line(host, f"{label}: ready at {head}")]


def test_an_ended_pull_request_below_its_limit_gets_no_round_line(
    tmp_path: Path,
) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    head = host.pull_request.head_sha
    seed_record(
        host,
        finished_round(
            1, head_before=head, head_after=None, result=OutcomeResult.READY
        ),
    )
    stage.watcher().poll()
    assert stage.lines == [watch_line(host, "no round: the pull request ended: ready")]
    assert host.writes() == []


def test_a_merging_marker_on_an_open_pull_request_is_handed_off(
    tmp_path: Path,
) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    pushed = finished_round(
        1,
        head_before=host.pull_request.head_sha,
        head_after="b" * 40,
        result=OutcomeResult.MERGING,
    )
    assert pushed.outcome is not None
    seed_record(host, pushed)
    stage.watcher().poll()
    reason = merge_not_confirmed_reason(pushed.outcome.head)
    assert stage.lines == [watch_line(host, f"end: handed to a person ({reason})")]
    assert len(recorded_rounds(host)) == 1
    assert outcomes(host) == [OutcomeResult.HANDED_TO_PERSON]
    assert HostMethod.MERGE not in host.methods()


def test_a_failed_readiness_read_fails_the_poll_and_the_next_applies_the_rule(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage, host = over_stage(tmp_path)
    readiness(host, ChecksState.SUCCESS)
    host.fail(HostMethod.READ_MERGE_READINESS, HostError("the read broke"))
    watcher = stage.watcher()
    with caplog.at_level(logging.ERROR, logger=watcher_module.__name__):
        assert watcher.poll().failed
    assert [r.getMessage() for r in caplog.records] == [
        f"{host.pull_request.url}: the read broke"
    ]
    assert host.writes() == []
    assert not watcher.poll().failed
    assert outcomes(host) == [OutcomeResult.READY]
