"""The `watch` command, through Typer."""

import os
import signal
from pathlib import Path

import pytest
from typer.testing import CliRunner, Result

from agent_pr_responder import cli
from agent_pr_responder.cli import app
from agent_pr_responder.host.github import PAGE_SIZE
from agent_pr_responder.respond_report import render_respond_report
from agent_pr_responder.round import RoundRun
from agent_pr_responder.watch import watcher as watcher_module
from tests.support.config_text import section, watch_table
from tests.support.dry_round_setup import (
    REVIEWER,
    URL,
    empty_threads,
    host_calls,
    open_pull_request,
)
from tests.support.dry_rounds import answer, prepared, round_run
from tests.support.gh import (
    comments_argv,
    open_pull_requests_argv,
    pull_request_argv,
    recorded_calls,
    result,
    reviews_argv,
    viewer_argv,
)
from tests.support.pages import open_pull_requests_page, pull_request_page
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    failing_runner,
    load_fixture,
)
from tests.support.round_setup import repository

pytestmark = pytest.mark.usefixtures("restored_sigterm")

KEY = "github.com/cli/cli"
SECTION = section(KEY, f'["{REVIEWER}"]')
WATCHED = SECTION + watch_table(120)
HOST_LINE = f"watching github.com: {KEY}\n"


def write_config(home: Path, text: str = WATCHED) -> None:
    path = home / ".config" / "agent-pr-responder" / "config.toml"
    path.parent.mkdir(parents=True)
    path.write_text(text, encoding="utf-8")


def invoke(home: Path, runner: ReplayingCommandRunner, *args: str) -> Result:
    return CliRunner().invoke(
        app,
        [*args],
        obj=runner,
        env={"HOME": str(home), "XDG_STATE_HOME": str(home / "state")},
    )


def listing(urls: list[str]) -> ExpectedCall:
    page = result(open_pull_requests_page(urls))
    return ExpectedCall(open_pull_requests_argv(PAGE_SIZE), page)


def due_calls() -> list[ExpectedCall]:
    """One poll's reads over a pull request with a due review and no record."""
    review: dict[str, object] = {
        "id": "PRR_1",
        "author": {"__typename": "User", "login": REVIEWER},
        "submittedAt": "2026-11-30T10:00:00Z",
        "comments": {"nodes": []},
    }
    comments = result(pull_request_page("comments", []))
    reviews = result(pull_request_page("reviews", [review]))
    return [
        listing([URL]),
        ExpectedCall(viewer_argv(), result(load_fixture("viewer.json"))),
        ExpectedCall(pull_request_argv(), result(open_pull_request("abc"))),
        ExpectedCall(comments_argv(PAGE_SIZE), comments),
        ExpectedCall(reviews_argv(PAGE_SIZE), reviews),
    ]


def test_help_lists_watch() -> None:
    outcome = CliRunner().invoke(app, ["--help"])
    assert outcome.exit_code == 0
    assert "watch" in outcome.stdout


def test_once_with_nothing_open_prints_the_host_line(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner([listing([])])
    outcome = invoke(tmp_path, runner, "watch", "--once")
    assert outcome.exit_code == 0, outcome.stderr
    assert outcome.stdout == HOST_LINE
    runner.assert_all_called()


def test_once_runs_a_due_round_and_prints_its_report(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    run = round_run(repository(), prepared(the_answer=answer("rejected")))
    calls: list[object] = []

    def replaced(url: str, *_: object, **options: object) -> RoundRun:
        calls.append((url, options["dry_run"], options["unattended"]))
        return run

    monkeypatch.setattr(watcher_module, "run_round", replaced)
    write_config(tmp_path)
    runner = ReplayingCommandRunner(due_calls())
    outcome = invoke(tmp_path, runner, "watch", "--once")
    assert outcome.exit_code == 0, outcome.stderr
    assert calls == [(URL, False, True)]
    assert f"  {URL}  run: review PRR_1 by {REVIEWER}" in outcome.stdout
    # The report is what `respond` prints, to the last byte.
    assert outcome.stdout.endswith("\n" + render_respond_report(run))
    runner.assert_all_called()


def test_once_dry_run_reads_and_writes_nothing(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner(due_calls())
    outcome = invoke(tmp_path, runner, "watch", "--once", "--dry-run")
    assert outcome.exit_code == 0, outcome.stderr
    assert f"  {URL}  would run: review PRR_1 by {REVIEWER}" in outcome.stdout
    runner.assert_all_called()
    assert not (tmp_path / "state").exists()


def test_once_with_a_failed_listing_exits_1(tmp_path: Path) -> None:
    write_config(tmp_path)
    failed = result("", 1, "gh: something broke")
    runner = ReplayingCommandRunner(
        [ExpectedCall(open_pull_requests_argv(PAGE_SIZE), failed)]
    )
    outcome = invoke(tmp_path, runner, "watch", "--once")
    assert outcome.exit_code == 1
    logged = (
        "agent_pr_responder.watch.watcher: cannot list pull requests on github.com:"
    )
    assert logged in outcome.stderr
    assert "something broke" in outcome.stderr
    runner.assert_all_called()


@pytest.mark.parametrize("mode", [(), ("--once",)], ids=["loop", "once"])
@pytest.mark.parametrize(
    ("text", "named"),
    [
        (SECTION, "watch.poll_seconds"),
        ("[repositories]\n" + watch_table(120), "repositories"),
    ],
    ids=["no watch table", "no repository"],
)
def test_a_startup_error_exits_1_with_no_call(
    tmp_path: Path, text: str, named: str, mode: tuple[str, ...]
) -> None:
    write_config(tmp_path, text)
    runner = failing_runner()
    outcome = invoke(tmp_path, runner, "watch", *mode)
    assert outcome.exit_code == 1
    line = outcome.stderr.strip().splitlines()[-1]
    assert line.startswith("error:")
    assert named in line
    assert runner.calls == []


def test_sigterm_exits_130(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def not_installed(*_: object) -> None:
        raise AssertionError("the command did not install its handler")

    def terminated(*_: object, **__: object) -> None:
        os.kill(os.getpid(), signal.SIGTERM)

    # Should the command install nothing, the test fails and the process lives.
    signal.signal(signal.SIGTERM, not_installed)
    monkeypatch.setattr(cli, "watch", terminated)
    write_config(tmp_path)
    outcome = invoke(tmp_path, failing_runner(), "watch")
    # Typer turns KeyboardInterrupt into Exit(130), as for `SIGINT`.
    assert outcome.exit_code == 130, outcome.output
    assert "Traceback" not in outcome.stderr


@pytest.mark.parametrize(
    "args", [("findings", URL), ("respond", URL, "--dry-run")], ids=["findings", "dry"]
)
def test_the_watch_table_changes_nothing_for_other_commands(
    tmp_path: Path, args: tuple[str, ...]
) -> None:
    outputs: list[str] = []
    for name, text in (("without", SECTION), ("with", WATCHED)):
        calls = (
            recorded_calls()
            if args[0] == "findings"
            else host_calls("abc", empty_threads())
        )
        runner = ReplayingCommandRunner(calls)
        write_config(tmp_path / name, text)
        outcome = invoke(tmp_path / name, runner, *args)
        assert outcome.exit_code == 0, outcome.stderr
        runner.assert_all_called()
        outputs.append(outcome.stdout)
    assert outputs[0] == outputs[1]
    assert URL in outputs[0]
