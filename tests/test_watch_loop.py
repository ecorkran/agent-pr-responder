"""`watch`: its startup, its loop and interval, and stopping on `SIGTERM`."""

import logging
import os
import signal
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import pytest

from agent_pr_responder.errors import ConfigError
from agent_pr_responder.round_record import RoundState
from agent_pr_responder.watch import PollResult, install_sigterm_handler, watch
from agent_pr_responder.watch import watch_loop as watch_loop_module
from tests.support.run_stage import RunStage, run_stage
from tests.support.scripted_worker import Step
from tests.support.watch_stage import (
    POLL_SECONDS,
    REPOSITORY_KEY,
    WatchStage,
    watch_line,
    watch_stage,
)
from tests.support.workspace_setup import REF


class StopLoop(Exception):
    """A test's way out of the loop."""


@dataclass
class ScriptedSleep:
    """Records each interval, runs the next action, and stops when none is left."""

    actions: list[Callable[[], None]]
    slept: list[float] = field(default_factory=list[float])

    def __call__(self, seconds: float) -> None:
        self.slept.append(seconds)
        if len(self.slept) > len(self.actions):
            raise StopLoop
        self.actions[len(self.slept) - 1]()


def without_watch_table(stage: WatchStage) -> None:
    stage.configure(REPOSITORY_KEY, poll_seconds=None)


@pytest.mark.parametrize(
    ("spoil", "cause"),
    [
        (WatchStage.break_configuration, "is not valid TOML"),
        (without_watch_table, "watch.poll_seconds"),
        (WatchStage.configure, "names no repository under repositories"),
    ],
    ids=["invalid", "no watch table", "no repository"],
)
def test_a_startup_error_comes_before_any_host_call(
    tmp_path: Path, spoil: Callable[[WatchStage], None], cause: str
) -> None:
    stage = watch_stage(tmp_path)
    spoil(stage)
    sleep = ScriptedSleep([])
    with pytest.raises(ConfigError, match=cause):
        watch(stage.watcher(), stage.config, sleep, once=False)
    assert stage.hosts.calls == []
    assert stage.lines == []
    assert sleep.slept == []


def test_once_makes_one_poll_and_returns_its_result(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    sleep = ScriptedSleep([])
    result = watch(stage.watcher(), stage.config, sleep, once=True)
    assert result == PollResult(failed=False, poll_seconds=POLL_SECONDS)
    assert sleep.slept == []
    assert stage.lines == [
        f"watching {REF.host}: {REPOSITORY_KEY}",
        watch_line(host, "no round: no review is due"),
    ]


def test_each_sleep_takes_the_last_interval_a_poll_gave(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage = watch_stage(tmp_path)
    sleep = ScriptedSleep(
        [
            lambda: stage.configure(REPOSITORY_KEY, poll_seconds=60),
            stage.break_configuration,
            lambda: stage.configure(REPOSITORY_KEY, poll_seconds=None),
            lambda: stage.configure(REPOSITORY_KEY, poll_seconds=30),
        ]
    )
    with pytest.raises(StopLoop):
        watch(stage.watcher(), stage.config, sleep, once=False)
    assert sleep.slept == [POLL_SECONDS, 60, 60, 60, 30]
    logged = [
        record.getMessage()
        for record in caplog.records
        if record.name == watch_loop_module.__name__ and record.levelno >= logging.ERROR
    ]
    kept = "the configuration gave no interval; polling again in 60 seconds"
    assert logged == [kept] * 2
    # The first, second and last polls had a configuration to list from.
    assert len(stage.hosts.calls) == 3


def send_sigterm() -> None:
    """Send this process the signal a service manager stops it with."""
    os.kill(os.getpid(), signal.SIGTERM)


def due_run_stage(tmp_path: Path) -> RunStage:
    """A pull request an unattended run starts a round on."""
    stage = run_stage(tmp_path)
    stage.review()
    return stage


def assert_lock_free(stage: RunStage) -> None:
    with stage.local.workspace.run_lock():
        pass


@pytest.mark.usefixtures("restored_sigterm")
def test_sigterm_while_the_worker_runs_records_nothing(tmp_path: Path) -> None:
    install_sigterm_handler()
    stage = due_run_stage(tmp_path)
    stage.answers(T1="rejected")
    worktrees: list[Path] = []

    def terminate(worktree: Path) -> None:
        worktrees.append(worktree)
        send_sigterm()

    stage.worker.steps[0] = Step(edit=terminate)
    with pytest.raises(KeyboardInterrupt):
        stage.run(unattended=True)
    # The round is recorded as started only once the worker has answered.
    assert stage.host.writes() == []
    (worktree,) = worktrees
    assert not worktree.exists()
    assert_lock_free(stage)


@pytest.mark.usefixtures("restored_sigterm")
def test_sigterm_after_the_started_record_leaves_the_round_started(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    install_sigterm_handler()
    stage = due_run_stage(tmp_path)
    stage.answers(T1="rejected")

    def terminate(*arguments: object) -> None:
        send_sigterm()

    monkeypatch.setattr(stage.host, "reply_to_thread", terminate)
    with pytest.raises(KeyboardInterrupt):
        stage.run(unattended=True)
    (left,) = stage.rounds()
    assert left.state is RoundState.STARTED
    assert not stage.local.paths.worktree.exists()
    assert_lock_free(stage)
