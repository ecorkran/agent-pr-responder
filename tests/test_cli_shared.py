"""The commands on a shared instance, through Typer (slice 110 design, D11)."""

from __future__ import annotations

import os
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

import pytest
from typer.testing import CliRunner, Result

from agent_pr_responder import cli
from agent_pr_responder import instance as instance_module
from agent_pr_responder.cli import app
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.process import OsUser
from agent_pr_responder.repository_access import RepositoryAccess
from agent_pr_responder.round_record import RoundState
from agent_pr_responder.shared_instance import SharedInstance
from agent_pr_responder.target import RepositoryRef
from agent_pr_responder.work_limit import WorkStarts
from agent_pr_responder.worker_user import WORKER_USER_VARIABLE
from tests.support.end_rounds import finished_round
from tests.support.host_setup import (
    add_review,
    answer_threads,
    recorded_rounds,
    seed_record,
)
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.round_helpers import NOW, fixed_clock
from tests.support.shared_stage import SharedHome, current_user, shared_home
from tests.support.shared_text import SHARED_REPOSITORY
from tests.support.shared_watch import (
    FIX_TEXT,
    LIST_TEXT,
    REVIEWERS,
    SharedStage,
    shared_stage,
)

OFF_TEXT = f'{REVIEWERS}[defaults]\nrespond = "off"\n'


@dataclass
class Commands:
    """A home whose commands reach the hosts and the script of a stage."""

    home: SharedHome
    stage: SharedStage

    def run(self, *arguments: str) -> Result:
        """Run a command as the instance's administrator does."""
        return CliRunner().invoke(app, list(arguments), obj=self.home.runner)

    def due(self) -> RecordingHost:
        """A pull request with a review that the worker's script answers."""
        host = self.stage.open()
        add_review(host)
        answer_threads(host, self.stage.worker, {"T1": "fixed"})
        return host

    def counted(self) -> int:
        """The jobs of the day, as the instance counts them."""
        return WorkStarts(self.home.state, fixed_clock).count(SHARED_REPOSITORY)


class FixedDatetime:
    """Stands in for `datetime` in the CLI module, at the time of the stage."""

    @staticmethod
    def now(tz: object = None) -> datetime:
        return NOW


@pytest.fixture
def make(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[[str], Commands]:
    """Commands on a repository with this settings file."""

    def made(team_file: str) -> Commands:
        home = shared_home(tmp_path, monkeypatch)
        (tmp_path / "stage").mkdir()
        stage = shared_stage(tmp_path / "stage", team_file)

        def find_worker(name: str) -> OsUser:
            return current_user()

        def access(
            self: SharedInstance, ref: RepositoryRef, purpose: TokenPurpose
        ) -> RepositoryAccess:
            return stage.access(ref, purpose)

        monkeypatch.setattr(cli, "datetime", FixedDatetime)
        monkeypatch.setenv(WORKER_USER_VARIABLE, "worker")
        monkeypatch.setattr(os, "geteuid", lambda: 0)
        monkeypatch.setattr(instance_module, "find_os_user", find_worker)
        monkeypatch.setattr(instance_module, "open_without_redirect", home.api.open)
        monkeypatch.setattr(SharedInstance, "access", access)
        monkeypatch.setattr(cli, "ProcessWorker", lambda: stage.worker)
        return Commands(home, stage)

    return made


Make = Callable[[str], Commands]


@pytest.mark.parametrize("dry_run", [False, True])
def test_respond_runs_a_round_and_counts_it(make: Make, dry_run: bool) -> None:
    commands = make(FIX_TEXT)
    host = commands.due()
    arguments = ["respond", host.pull_request.url, *["--dry-run"] * dry_run]

    outcome = commands.run(*arguments)

    assert outcome.exit_code == 0, outcome.stderr
    assert "Writes as     example-app on github.com\n" in outcome.stdout
    assert "On behalf of  alice\n" in outcome.stdout
    assert "Operator" not in outcome.stdout
    assert commands.counted() == 1
    assert (host.writes() == []) is dry_run


def test_end_applies_the_rule(make: Make) -> None:
    commands = make(FIX_TEXT)
    host = commands.stage.open()
    head = host.pull_request.head_sha
    seed_record(
        host, finished_round(1, head_before=head, state=RoundState.HANDED_TO_PERSON)
    )
    outcome = commands.run("end", host.pull_request.url)
    assert outcome.exit_code == 1
    assert "error: round 1 was handed to a person" in outcome.stderr
    assert len(recorded_rounds(host)) == 1


@pytest.mark.parametrize(
    ("command", "text", "reason"),
    [
        ("respond", OFF_TEXT, 'nothing is done with it: respond is "off"'),
        ("end", OFF_TEXT, 'nothing is done with it: respond is "off"'),
        ("findings", OFF_TEXT, 'nothing is done with it: respond is "off"'),
        ("end", LIST_TEXT, "its findings are listed, not fixed"),
    ],
)
def test_a_mode_that_does_not_fit_is_refused_with_no_token_that_can_push(
    make: Make, command: str, text: str, reason: str
) -> None:
    commands = make(text)
    host = commands.due()
    outcome = commands.run(command, host.pull_request.url)
    assert (outcome.exit_code, outcome.stdout) == (1, "")
    assert outcome.stderr.splitlines()[-1].endswith(reason)
    assert {purpose for _, purpose in commands.stage.reached} == {TokenPurpose.LIST}
    assert host.methods() == [HostMethod.READ_PULL_REQUEST]


@pytest.mark.parametrize("text", [FIX_TEXT, LIST_TEXT], ids=["fix", "list"])
def test_findings_reads_both_other_modes(make: Make, text: str) -> None:
    commands = make(text)
    host = commands.due()
    outcome = commands.run("findings", host.pull_request.url)
    assert outcome.exit_code == 0, outcome.stderr
    assert "Findings: 1   (unresolved threads started by: reviewer; " in outcome.stdout
    assert "Squadron threads by example-app or alice)" in outcome.stdout
    assert "Author        alice\n" in outcome.stdout
    assert {purpose for _, purpose in commands.stage.reached} == {TokenPurpose.LIST}
    assert host.writes() == []


@pytest.mark.usefixtures("restored_sigterm")
def test_watch_goes_through_the_repositories(make: Make) -> None:
    commands = make(FIX_TEXT)
    host = commands.due()
    left = commands.home.state / "jobs" / "left"
    left.mkdir(parents=True)

    outcome = commands.run("watch", "--once")

    assert outcome.exit_code == 0, outcome.stderr
    first, second, *_ = outcome.stdout.splitlines()
    assert first == f"watching github.com as example-app: {SHARED_REPOSITORY}"
    assert f"{host.pull_request.url}  run (fix, for alice): review PRR_1" in second
    assert recorded_rounds(host)[0].state is RoundState.FINISHED
    assert commands.counted() == 1
    assert not left.exists()


def test_a_repository_that_is_not_served_is_refused(make: Make) -> None:
    commands = make(FIX_TEXT)
    host = commands.stage.open(repository="other")
    outcome = commands.run("respond", host.pull_request.url)
    assert outcome.exit_code == 1
    assert 'has no section shared.repositories."github.com/owner/other"' in (
        outcome.stderr
    )
    assert host.calls == []


def test_report_is_still_refused(make: Make) -> None:
    outcome = make(FIX_TEXT).run("report")
    assert outcome.exit_code == 1
    assert "that is not built yet" in outcome.stderr
