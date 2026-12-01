"""The `end` command, through Typer and a replaying `gh`."""

import json
from datetime import UTC, datetime
from pathlib import Path

import pytest
from typer.testing import CliRunner, Result

from review_agent import cli
from review_agent.cli import app
from review_agent.host import github_mutations
from review_agent.host.github import PAGE_SIZE
from review_agent.round_record import (
    ROUND_RECORD_MARKER,
    SCHEMA_VERSION,
    Outcome,
    OutcomeResult,
    Round,
    RoundRecord,
    RoundState,
    render_round_record,
)
from tests.support.config_text import section
from tests.support.dry_round_setup import (
    OPERATOR,
    URL,
    empty_threads,
    host_calls,
)
from tests.support.gh import (
    comments_argv,
    merge_readiness_argv,
    mutation_argv,
    result,
    threads_argv,
)
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)

CONFIG = section("github.com/cli/cli", '["copilot-pull-request-reviewer"]')
HEAD = "abc"
NOW = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)
COMMENT_ID = "IC_1"


class FixedDatetime:
    """Stands in for `datetime` in the CLI module: `now` is always `NOW`."""

    @staticmethod
    def now(tz: object = None) -> datetime:
        return NOW


@pytest.fixture(autouse=True)
def fixed_clock(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli, "datetime", FixedDatetime)


def write_config(home: Path) -> None:
    path = home / ".config" / "review-agent" / "config.toml"
    path.parent.mkdir(parents=True)
    path.write_text(CONFIG, encoding="utf-8")


def end(home: Path, runner: ReplayingCommandRunner, *args: str) -> Result:
    return CliRunner().invoke(
        app,
        ["end", URL, *args],
        obj=runner,
        env={"HOME": str(home), "XDG_STATE_HOME": str(home / "state")},
    )


def finished_round(head_after: str | None) -> Round:
    return Round(
        number=1,
        state=RoundState.FINISHED,
        head_before=HEAD,
        head_after=head_after,
        started_at=datetime(2026, 11, 27, tzinfo=UTC),
    )


def comments_call(body: str) -> ExpectedCall:
    node = {
        "id": COMMENT_ID,
        "author": {"login": OPERATOR},
        "body": body,
        "createdAt": "2026-11-27T12:00:00Z",
        "url": f"{URL}#issuecomment-1",
    }
    connection = {
        "pageInfo": {"hasNextPage": False, "endCursor": None},
        "nodes": [node],
    }
    page = {"data": {"repository": {"pullRequest": {"comments": connection}}}}
    return ExpectedCall(comments_argv(PAGE_SIZE), result(json.dumps(page)))


def record_of(round_: Round) -> str:
    return render_round_record(
        RoundRecord(schema_version=SCHEMA_VERSION, rounds=[round_])
    )


def reads(body: str) -> list[ExpectedCall]:
    """The reads up to the comments."""
    calls = host_calls(HEAD)[:3]
    calls[2] = comments_call(body)
    return calls


def passing_readiness() -> ExpectedCall:
    payload = json.loads(load_fixture("merge-readiness-passing.json"))
    pull = payload["data"]["repository"]["pullRequest"]
    pull["headRefOid"] = HEAD
    pull["commits"]["nodes"][0]["commit"]["oid"] = HEAD
    return ExpectedCall(merge_readiness_argv(), result(json.dumps(payload)))


def passing_reads() -> list[ExpectedCall]:
    return [
        *reads(record_of(finished_round(None))),
        ExpectedCall(threads_argv(PAGE_SIZE), result(empty_threads())),
        passing_readiness(),
    ]


def ready_write() -> ExpectedCall:
    ended = finished_round(None).model_copy(
        update={
            "outcome": Outcome(
                result=OutcomeResult.READY, head=HEAD, reason=None, decided_at=NOW
            )
        }
    )
    argv = mutation_argv(
        github_mutations.UPDATE_COMMENT_MUTATION,
        {"id": COMMENT_ID, "body": record_of(ended)},
    )
    return ExpectedCall(argv, result(load_fixture("updateIssueComment.json")))


def test_a_pass_is_recorded_as_ready(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner([*passing_reads(), ready_write()])
    outcome = end(tmp_path, runner)
    assert outcome.exit_code == 0, outcome.stderr
    assert "Result        Ready: the checks passed" in outcome.stdout
    assert "set merge_method" in outcome.stdout
    runner.assert_all_called()
    assert '"result":"ready"' in runner.calls[-1].argv[-1].replace(" ", "")


def test_a_dry_run_replays_no_write(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner(passing_reads())
    outcome = end(tmp_path, runner, "--dry-run")
    assert outcome.exit_code == 0, outcome.stderr
    assert "Result        Would pass: record ready;" in outcome.stdout
    runner.assert_all_called()


def test_a_refusal_below_the_limit_exits_1(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner(reads(record_of(finished_round("def"))))
    outcome = end(tmp_path, runner)
    assert outcome.exit_code == 1
    assert outcome.stderr.strip().splitlines()[-1] == (
        "error: round 1 waits for a review"
    )
    runner.assert_all_called()


def test_an_unreadable_record_exits_1(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner(reads(ROUND_RECORD_MARKER))
    outcome = end(tmp_path, runner)
    assert outcome.exit_code == 1
    assert "no fenced block" in outcome.stderr
    runner.assert_all_called()
