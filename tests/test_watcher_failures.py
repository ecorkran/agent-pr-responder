"""`Watcher.poll` when something fails: what is logged, kept and tried again."""

import logging
from collections.abc import Callable
from dataclasses import replace
from functools import partial
from pathlib import Path

import pytest

from agent_pr_responder.errors import (
    HostError,
    HostWriteError,
    WorkerError,
    WorkspaceError,
)
from agent_pr_responder.host.port import PullRequestComment
from agent_pr_responder.round import CRASHED_ROUND_REASON, run_round
from agent_pr_responder.round_record import RoundState, Verdict
from agent_pr_responder.settings_source import ConfigSettingsSource
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.watch import PollResult
from agent_pr_responder.watch import watcher as watcher_module
from tests.support.config_text import repository_config
from tests.support.host_setup import (
    REVIEWER,
    add_review,
    answer_threads,
    recorded_rounds,
    seed_record,
)
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.round_helpers import open_thread
from tests.support.run_stage import recorded_round
from tests.support.scripted_worker import ScriptedWorker, Step, answer_message, write
from tests.support.watch_stage import (
    EXAMINATION,
    POLL_SECONDS,
    REPOSITORY_KEY,
    WatchStage,
    watch_line,
    watch_stage,
)
from tests.support.workspace_setup import REF

FAILED = PollResult(failed=True, poll_seconds=POLL_SECONDS)
NOT_LOADED = PollResult(failed=True, poll_seconds=None)
SECOND_REF = replace(REF, number=2)
ENTERPRISE_KEY = "ghe.example/owner/name"
ENTERPRISE_REF = PullRequestRef("ghe.example", "owner", "name", 2)
CRASHED_AGE = repository_config([REVIEWER]).crashed_round_age_seconds


def watcher_errors(caplog: pytest.LogCaptureFixture) -> list[str]:
    """The message of every error the watcher itself logged."""
    return [
        record.getMessage()
        for record in caplog.records
        if record.name == watcher_module.__name__ and record.levelno >= logging.ERROR
    ]


def test_one_failed_examination_leaves_the_others(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage = watch_stage(tmp_path)
    broken = stage.hosts.add(REF)
    other = stage.hosts.add(SECOND_REF)
    broken.fail(HostMethod.READ_PULL_REQUEST, HostError("the read broke"))
    watcher = stage.watcher()
    assert watcher.poll() == FAILED
    assert other.methods() == EXAMINATION
    url = broken.pull_request.url
    assert watcher_errors(caplog) == [f"{url}: the read broke"]
    assert stage.lines == [watch_line(other, "no round: no review is due")]
    assert not watcher.poll().failed
    assert broken.methods() == [HostMethod.READ_PULL_REQUEST, *EXAMINATION]


def test_a_held_run_lock_fails_the_poll_and_the_round_comes_later(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    add_review(host)
    watcher = stage.watcher()
    with stage.local.workspace.run_lock():
        assert watcher.poll() == FAILED
    (message,) = watcher_errors(caplog)
    assert "a run is in progress" in message
    assert host.writes() == []
    assert not watcher.poll().failed
    (finished,) = recorded_rounds(host)
    assert finished.state is RoundState.FINISHED


class HandedOffMeanwhile(RecordingHost):
    """A hand-off appears between the first read of the comments and the second."""

    def read_comments(self, ref: PullRequestRef) -> list[PullRequestComment]:
        if self.methods().count(HostMethod.READ_COMMENTS) == 1:
            handed = recorded_round(1, RoundState.HANDED_TO_PERSON, review_id="PRR_0")
            seed_record(self, handed)
        return super().read_comments(ref)


def test_a_hand_off_after_the_examination_stops_the_round(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF, HandedOffMeanwhile)
    add_review(host)
    answer_threads(host, stage.worker, {"T1": "rejected"})
    watcher = stage.watcher()
    assert watcher.poll() == FAILED
    url = host.pull_request.url
    refusal = "round 1 was handed to a person"
    assert watcher_errors(caplog) == [f"{url}: {refusal}"]
    assert host.writes() == []
    assert stage.worker.prompts == []
    stage.lines.clear()
    assert not watcher.poll().failed
    assert stage.lines == [watch_line(host, f"no round: {refusal}")]


def test_a_carried_failure_is_reported_and_logged_once(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    add_review(host)
    host.threads.append(open_thread("T1"))
    stage.worker.steps.append(Step(raises=WorkerError("the worker broke")))
    watcher = stage.watcher()
    assert watcher.poll() == FAILED
    _, report = stage.lines
    assert host.pull_request.url in report
    assert "the worker broke" in report
    # One record, the round's own: the watcher does not log the failure again.
    logged = [r.getMessage() for r in caplog.records if r.levelno >= logging.ERROR]
    assert logged == ["the round failed"]
    assert watcher_errors(caplog) == []
    stage.lines.clear()
    assert not watcher.poll().failed
    assert stage.lines == [watch_line(host, "no round: round 1 was handed to a person")]


def test_an_unwritten_hand_off_is_closed_once_the_round_is_old(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    add_review(host)
    answer_threads(host, stage.worker, {"T1": "rejected"})
    # The started round is written, the reply fails, and the first update of
    # the record comment is then the hand-off, which fails too.
    host.fail(HostMethod.REPLY_TO_THREAD, HostWriteError("the reply broke"))
    host.fail(HostMethod.UPDATE_COMMENT, HostWriteError("the write broke"))
    watcher = stage.watcher()
    assert watcher.poll() == FAILED
    (kept,) = recorded_rounds(host)
    assert kept.state is RoundState.STARTED
    writes = len(host.writes())
    stage.clock.advance(CRASHED_AGE)
    stage.lines.clear()
    assert not watcher.poll().failed
    (waiting,) = stage.lines
    assert "no round: round 1 of" in waiting
    assert "is still recorded as started" in waiting
    assert len(host.writes()) == writes
    stage.clock.advance(1)
    assert not watcher.poll().failed
    (closed,) = recorded_rounds(host)
    assert closed.state is RoundState.HANDED_TO_PERSON
    assert closed.reason == CRASHED_ROUND_REASON
    assert len(stage.worker.prompts) == 1


def test_one_hosts_failed_listing_leaves_the_other_and_keeps_its_lines(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage = watch_stage(tmp_path, REPOSITORY_KEY, ENTERPRISE_KEY)
    public = stage.hosts.add(REF)
    enterprise = stage.hosts.add(ENTERPRISE_REF)
    # The hosts are listed in sorted order, so the third call is the second
    # poll's listing of the enterprise host.
    stage.hosts.fail(
        HostMethod.LIST_OPEN_PULL_REQUESTS, HostError("the list broke"), on_call=3
    )
    watcher = stage.watcher()
    assert not watcher.poll().failed
    assert len(stage.lines) == 2
    assert watcher.poll() == FAILED
    assert watcher_errors(caplog) == [
        "cannot list pull requests on ghe.example: the list broke"
    ]
    assert enterprise.methods() == EXAMINATION
    assert public.methods() == EXAMINATION * 2
    assert not watcher.poll().failed
    # Neither line is printed again: the failed listing forgot nothing.
    assert len(stage.lines) == 2


@pytest.mark.parametrize(
    ("spoil", "cause"),
    [
        (WatchStage.break_configuration, "is not valid TOML"),
        (
            partial(WatchStage.configure, poll_seconds=None),
            "watch.poll_seconds",
        ),
    ],
    ids=["invalid", "no watch table"],
)
def test_a_configuration_that_does_not_load_fails_the_poll(
    tmp_path: Path,
    caplog: pytest.LogCaptureFixture,
    spoil: Callable[[WatchStage], None],
    cause: str,
) -> None:
    stage = watch_stage(tmp_path)
    stage.hosts.add(REF)
    watcher = stage.watcher()
    spoil(stage)
    assert watcher.poll() == NOT_LOADED
    assert stage.hosts.calls == []
    (message,) = watcher_errors(caplog)
    assert cause in message
    # The next poll reads the file again.
    stage.configure(REPOSITORY_KEY)
    assert not watcher.poll().failed


def test_a_run_by_hand_during_a_round_fails_on_the_run_lock(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    add_review(host)
    host.threads.append(open_thread("T1"))
    with stage.local.workspace.run_lock() as lock:
        lock_path = lock.path
    refused: list[str] = []

    def respond_by_hand_then_fix(worktree: Path) -> None:
        calls = (len(host.calls), len(stage.hosts.calls))
        with pytest.raises(WorkspaceError) as raised:
            run_round(
                host.pull_request.url,
                ConfigSettingsSource(stage.config),
                stage.hosts,
                stage.local.workspace,
                ScriptedWorker([]),
                stage.clock.now,
                dry_run=False,
                unattended=False,
            )
        assert (len(host.calls), len(stage.hosts.calls)) == calls
        refused.append(str(raised.value))
        write("file.txt", "two\n")(worktree)

    answer = answer_message(T1=("fixed", "On T1."))
    stage.worker.steps.append(Step(answer, respond_by_hand_then_fix))
    assert not stage.watcher().poll().failed
    (message,) = refused
    assert str(lock_path) in message
    (finished,) = recorded_rounds(host)
    assert finished.state is RoundState.FINISHED
    assert finished.verdicts == {"T1": Verdict.FIXED}
