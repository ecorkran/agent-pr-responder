"""`respond` and `watch` resolve and check the worker user (design D3, D7).

Marked `real_worker_user`: these tests use the command line's own resolution,
not the suite's stub, with `os.geteuid` patched so they pass as any user.
"""

from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from pathlib import Path

import pytest
from typer.testing import CliRunner, Result

from agent_pr_responder import cli, instance
from agent_pr_responder.cli import app
from agent_pr_responder.process import OsUser
from agent_pr_responder.worker_user import WORKER_USER_VARIABLE
from agent_pr_responder.workspace import Workspace
from tests import test_cli, test_cli_end, test_cli_report
from tests.support.dry_round_setup import URL
from tests.support.replaying_runner import (
    ReplayingCommandRunner,
    failing_runner,
)

pytestmark = pytest.mark.real_worker_user

ROOT_UID = 0
PLAIN_UID = 1000
COMMANDS = [["respond", URL], ["watch", "--once"]]
COMMAND_IDS = ["respond", "watch"]
WORKER = OsUser("worker", 10001, 10001, Path("/home/worker"))


class StopHere(Exception):
    """The test's own stop, raised where `check_isolation` is called."""


def invoke(
    home: Path,
    runner: ReplayingCommandRunner,
    arguments: Sequence[str],
    variable: str | None,
    extra: dict[str, str | None] | None = None,
) -> Result:
    env: dict[str, str | None] = {
        "HOME": str(home),
        "XDG_STATE_HOME": str(home / "state"),
        WORKER_USER_VARIABLE: variable,
        "GH_CONFIG_DIR": None,
        "XDG_CONFIG_HOME": None,
        **(extra or {}),
    }
    return CliRunner().invoke(app, list(arguments), obj=runner, env=env)


def find_worker(name: str) -> OsUser:
    """Stands in for `find_os_user`: the user exists whatever its name."""
    return WORKER


def as_user(monkeypatch: pytest.MonkeyPatch, uid: int) -> None:
    monkeypatch.setattr(os, "geteuid", lambda: uid)


@pytest.mark.parametrize("arguments", COMMANDS, ids=COMMAND_IDS)
@pytest.mark.parametrize("variable", [None, ""], ids=["unset", "empty"])
def test_root_without_the_variable_is_refused_before_the_configuration(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    arguments: list[str],
    variable: str | None,
) -> None:
    as_user(monkeypatch, ROOT_UID)
    runner = failing_runner()
    outcome = invoke(tmp_path, runner, arguments, variable)
    assert outcome.exit_code == 1
    lines = outcome.stderr.strip().splitlines()
    assert len(lines) == 1
    assert lines[0].startswith("error:")
    assert WORKER_USER_VARIABLE in lines[0]
    assert "config.toml" not in lines[0]
    assert runner.calls == []


@pytest.mark.parametrize("arguments", COMMANDS, ids=COMMAND_IDS)
def test_not_root_with_the_variable_set_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, arguments: list[str]
) -> None:
    as_user(monkeypatch, PLAIN_UID)
    runner = failing_runner()
    outcome = invoke(tmp_path, runner, arguments, "worker")
    assert outcome.exit_code == 1
    assert "not root" in outcome.stderr
    assert runner.calls == []


@pytest.mark.parametrize(
    "arguments",
    # A real `respond` reads the commit identity (a git call) before the
    # configuration; a dry run does not, so it shows there is no probe call.
    [["respond", URL, "--dry-run"], ["watch", "--once"]],
    ids=COMMAND_IDS,
)
def test_not_root_without_the_variable_gets_to_the_configuration(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, arguments: list[str]
) -> None:
    as_user(monkeypatch, PLAIN_UID)
    runner = failing_runner()
    outcome = invoke(tmp_path, runner, arguments, None)
    assert outcome.exit_code == 1
    line = outcome.stderr.strip().splitlines()[-1]
    assert line.startswith("error:")
    assert str(config_path_under(tmp_path)) in line
    assert WORKER_USER_VARIABLE not in line
    assert runner.calls == []


def config_path_under(home: Path) -> Path:
    return home / ".config" / "agent-pr-responder" / "config.toml"


def run_findings(home: Path) -> Result:
    test_cli.write_config(home)
    runner = ReplayingCommandRunner(test_cli.recorded_calls())
    outcome = CliRunner().invoke(
        app,
        ["findings", test_cli.URL],
        obj=runner,
        env={"HOME": str(home), WORKER_USER_VARIABLE: None},
    )
    runner.assert_all_called()
    return outcome


def run_report(home: Path) -> Result:
    test_cli_report.write_config(home)
    comments = test_cli_report.comments_call(
        test_cli_report.record_of(test_cli_report.handed_round())
    )
    runner = ReplayingCommandRunner(
        test_cli_report.calls(test_cli_report.one_open(), comments)
    )
    outcome = test_cli_report.report(home, runner)
    runner.assert_all_called()
    return outcome


def run_end(home: Path) -> Result:
    test_cli_end.write_config(home)
    runner = ReplayingCommandRunner(test_cli_end.passing_reads())
    outcome = test_cli_end.end(home, runner, "--dry-run")
    runner.assert_all_called()
    return outcome


@pytest.mark.parametrize(
    "command", [run_findings, run_report, run_end], ids=["findings", "report", "end"]
)
def test_commands_that_run_nothing_in_a_worktree_run_as_root_without_the_variable(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    command: Callable[[Path], Result],
) -> None:
    monkeypatch.delenv(WORKER_USER_VARIABLE, raising=False)
    monkeypatch.setattr(cli, "datetime", test_cli_end.FixedDatetime)
    as_user(monkeypatch, ROOT_UID)
    outcome = command(tmp_path)
    assert outcome.exit_code == 0, outcome.stderr
    assert "error:" not in outcome.stderr


@pytest.mark.parametrize(
    ("gh_config_dir", "xdg_config_home", "named"),
    [
        (None, None, []),
        ("", "", []),
        ("/open/gh", None, [Path("/open/gh")]),
        (None, "/open", [Path("/open/gh")]),
        ("/a/gh", "/b", [Path("/a/gh"), Path("/b/gh")]),
    ],
    ids=["unset", "empty", "gh-dir", "xdg", "both"],
)
def test_respond_checks_the_home_the_configuration_and_the_gh_directories_set(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    gh_config_dir: str | None,
    xdg_config_home: str | None,
    named: list[Path],
) -> None:
    as_user(monkeypatch, ROOT_UID)
    monkeypatch.setattr(instance, "find_os_user", find_worker)
    asked: list[list[Path]] = []

    def stop(self: Workspace, hidden: Sequence[Path]) -> None:
        asked.append(list(hidden))
        raise StopHere

    monkeypatch.setattr(Workspace, "check_isolation", stop)
    with pytest.raises(StopHere):
        # Typer wraps nothing here: the exception reaches the invoker's result.
        outcome = invoke(
            tmp_path,
            failing_runner(),
            ["respond", URL],
            "worker",
            {"GH_CONFIG_DIR": gh_config_dir, "XDG_CONFIG_HOME": xdg_config_home},
        )
        assert outcome.exception is not None
        raise outcome.exception
    assert asked == [[tmp_path, config_path_under(tmp_path), *named]]
