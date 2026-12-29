"""The `report` command, through Typer and a replaying `gh`."""

from pathlib import Path

from typer.testing import CliRunner, Result

from agent_pr_responder.cli import app
from agent_pr_responder.host.github import PAGE_SIZE
from agent_pr_responder.round_record import (
    ROUND_RECORD_MARKER,
    Outcome,
    OutcomeResult,
    Round,
)
from tests.support.cli_records import comments_call, finished_round, record_of
from tests.support.config_text import section
from tests.support.dry_round_setup import OPERATOR, URL
from tests.support.gh import authored_pull_requests_argv, result, viewer_argv
from tests.support.pages import authored_pull_requests_page
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)
from tests.support.round_helpers import NOW

CONFIG = section("github.com/cli/cli", '["copilot-pull-request-reviewer"]')
REASON = "the host's checks failed (failure)"


def write_config(home: Path) -> None:
    path = home / ".config" / "agent-pr-responder" / "config.toml"
    path.parent.mkdir(parents=True)
    path.write_text(CONFIG, encoding="utf-8")


def report(home: Path, runner: ReplayingCommandRunner) -> Result:
    return CliRunner().invoke(
        app,
        ["report"],
        obj=runner,
        env={"HOME": str(home), "XDG_STATE_HOME": str(home / "state")},
    )


def calls(page: str, comments: ExpectedCall | None) -> list[ExpectedCall]:
    argv = authored_pull_requests_argv(
        PAGE_SIZE, owner="cli", name="cli", author=OPERATOR
    )
    found = [
        ExpectedCall(viewer_argv(), result(load_fixture("viewer.json"))),
        ExpectedCall(argv, result(page)),
    ]
    return found if comments is None else [*found, comments]


def handed_round() -> Round:
    handed = Outcome(
        result=OutcomeResult.HANDED_TO_PERSON,
        head="abc",
        reason=REASON,
        decided_at=NOW,
    )
    return finished_round(None).model_copy(update={"outcome": handed})


def one_open() -> str:
    return authored_pull_requests_page({URL: "OPEN"}, issue_count=1)


def test_the_counts_are_printed(tmp_path: Path) -> None:
    write_config(tmp_path)
    comments = comments_call(record_of(handed_round()))
    runner = ReplayingCommandRunner(calls(one_open(), comments))
    outcome = report(tmp_path, runner)
    assert outcome.exit_code == 0, outcome.stderr
    assert "Reviewed      1" in outcome.stdout
    assert "Share         100.0%  (1 of 1 reached a person)" in outcome.stdout
    assert f"{URL}  {REASON}" in outcome.stdout
    assert "set merge_method" in outcome.stdout
    runner.assert_all_called()


def test_no_reviewed_pull_request_exits_0(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner(calls(one_open(), comments_call(None)))
    outcome = report(tmp_path, runner)
    assert outcome.exit_code == 0, outcome.stderr
    assert "Share         no pull request was reviewed" in outcome.stdout
    runner.assert_all_called()


def test_an_unreadable_record_prints_the_report_then_exits_1(tmp_path: Path) -> None:
    write_config(tmp_path)
    comments = comments_call(ROUND_RECORD_MARKER)
    runner = ReplayingCommandRunner(calls(one_open(), comments))
    outcome = report(tmp_path, runner)
    assert outcome.exit_code == 1
    assert "Unreadable round records:" in outcome.stdout
    assert "no fenced block" in outcome.stderr
    runner.assert_all_called()


def test_a_listing_with_more_matches_than_nodes_prints_no_counts(
    tmp_path: Path,
) -> None:
    write_config(tmp_path)
    page = authored_pull_requests_page({URL: "OPEN"}, issue_count=2)
    runner = ReplayingCommandRunner(calls(page, None))
    outcome = report(tmp_path, runner)
    assert outcome.exit_code == 1
    assert outcome.stdout == ""
    assert outcome.stderr.strip().splitlines()[-1].startswith("error: ")
    assert "matched 2 pull requests" in outcome.stderr
    runner.assert_all_called()
