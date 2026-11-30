import json
import logging
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from typer.testing import CliRunner, Result

from review_agent import cli
from review_agent.cli import app
from review_agent.errors import WorkerError
from review_agent.host.github import PAGE_SIZE
from review_agent.round import RoundRun
from review_agent.round_record import (
    SCHEMA_VERSION,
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
    open_pull_request,
)
from tests.support.dry_rounds import answer, prepared, round_run
from tests.support.gh import comments_argv, pull_request_argv, recorded_calls, result
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    failing_runner,
)
from tests.support.round_setup import repository

CONFIG = section("github.com/cli/cli", '["copilot-pull-request-reviewer"]')


def write_config(home: Path) -> None:
    path = home / ".config" / "review-agent" / "config.toml"
    path.parent.mkdir(parents=True)
    path.write_text(CONFIG, encoding="utf-8")


def respond(home: Path, runner: ReplayingCommandRunner, *args: str) -> Result:
    return CliRunner().invoke(
        app,
        ["respond", *args],
        obj=runner,
        env={"HOME": str(home), "XDG_STATE_HOME": str(home / "state")},
    )


def last_stderr_line(outcome: Result) -> str:
    return outcome.stderr.strip().splitlines()[-1]


def test_without_dry_run_exits_before_any_call(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = failing_runner()
    outcome = respond(tmp_path, runner, URL)
    assert outcome.exit_code == 1
    assert "only `respond --dry-run` exists yet" in outcome.stderr
    assert runner.calls == []


def changed_pull_request(**fields: object) -> list[ExpectedCall]:
    calls = host_calls("abc")[:3]
    data = json.loads(open_pull_request("abc"))
    data["data"]["repository"]["pullRequest"].update(fields)
    calls[1] = ExpectedCall(pull_request_argv(), result(json.dumps(data)))
    return calls


def with_round_record(
    *states: RoundState, started_at: datetime = datetime(2026, 11, 27, tzinfo=UTC)
) -> list[ExpectedCall]:
    record = RoundRecord(
        schema_version=SCHEMA_VERSION,
        rounds=[
            Round(
                number=index + 1,
                state=state,
                head_before="h",
                started_at=started_at,
            )
            for index, state in enumerate(states)
        ],
    )
    node = {
        "id": "IC_1",
        "author": {"login": OPERATOR},
        "body": render_round_record(record),
        "createdAt": "2026-11-27T12:00:00Z",
        "url": f"{URL}#issuecomment-1",
    }
    connection = {
        "pageInfo": {"hasNextPage": False, "endCursor": None},
        "nodes": [node],
    }
    page = {"data": {"repository": {"pullRequest": {"comments": connection}}}}
    calls = host_calls("abc")[:3]
    calls[2] = ExpectedCall(comments_argv(PAGE_SIZE), result(json.dumps(page)))
    return calls


@pytest.mark.parametrize(
    ("calls", "message"),
    [
        (recorded_calls()[:3], "merged"),
        (changed_pull_request(author={"login": "someone"}), "opened by someone"),
        (changed_pull_request(isCrossRepository=True), "fork"),
        (
            changed_pull_request(headRepository={"viewerPermission": "READ"}),
            "READ permission",
        ),
        (
            # Younger than the configured age, so not a crashed round.
            with_round_record(
                RoundState.STARTED, started_at=datetime.now(UTC) - timedelta(hours=1)
            ),
            "older than 14400 seconds",
        ),
        (
            with_round_record(RoundState.FINISHED, RoundState.FINISHED),
            "the limit is 2",
        ),
    ],
    ids=["merged", "author", "fork", "permission", "started", "limit"],
)
def test_each_refusal_exits_1(
    tmp_path: Path, calls: list[ExpectedCall], message: str
) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner(calls)
    outcome = respond(tmp_path, runner, URL, "--dry-run")
    assert outcome.exit_code == 1
    assert message in last_stderr_line(outcome)
    runner.assert_all_called()
    state_dir = tmp_path / "state" / "review-agent"
    assert [path.name for path in state_dir.iterdir()] == ["lock"]


def test_nothing_to_answer(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner(host_calls("abc", empty_threads()))
    outcome = respond(tmp_path, runner, URL, "--dry-run")
    assert outcome.exit_code == 0, outcome.stderr
    assert "Findings      nothing to answer" in outcome.stdout
    assert (
        "Would do      wrote the round record: round 1, finished, nothing to answer"
        in outcome.stdout
    )
    runner.assert_all_called()


def test_unconfigured_repository_refused_before_any_call(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = failing_runner()
    outcome = respond(tmp_path, runner, "https://github.com/a/b/pull/1", "--dry-run")
    assert outcome.exit_code == 1
    assert runner.calls == []


# The paths below need a real clone and worker otherwise, so run_round is
# replaced; the paths before the workspace opens are tested above.


def replace_round(
    monkeypatch: pytest.MonkeyPatch, dry: RoundRun | BaseException
) -> None:
    def replaced(*_: object, **__: object) -> RoundRun:
        logging.getLogger("review_agent.round").info("worker: call 1 (answer): started")
        if isinstance(dry, BaseException):
            raise dry
        return dry

    monkeypatch.setattr(cli, "run_round", replaced)


def dry_round(failure: WorkerError | None = None) -> RoundRun:
    round_ = prepared(the_answer=answer("rejected"), failure=failure)
    return round_run(repository(), round_)


def test_prepared_round_is_printed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    replace_round(monkeypatch, dry_round())
    outcome = respond(tmp_path, failing_runner(), URL, "--dry-run")
    assert outcome.exit_code == 0, outcome.stderr
    assert "[1] T1  calc.py:4  rejected" in outcome.stdout
    assert "worker: call 1 (answer): started" in outcome.stderr


def test_failure_prints_the_report_then_the_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    replace_round(monkeypatch, dry_round(WorkerError("the model gave up")))
    outcome = respond(tmp_path, failing_runner(), URL, "--dry-run")
    assert outcome.exit_code == 1
    assert "handed to a person (the model gave up)" in outcome.stdout
    assert last_stderr_line(outcome) == "error: the model gave up"


def test_ctrl_c_prints_no_report(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    replace_round(monkeypatch, KeyboardInterrupt())
    outcome = respond(tmp_path, failing_runner(), URL, "--dry-run")
    # Typer turns KeyboardInterrupt into Exit(130), the SIGINT convention.
    assert outcome.exit_code == 130
    assert outcome.stdout == ""
    assert "Traceback" not in outcome.stderr


def test_help_shows_dry_run() -> None:
    outcome = CliRunner().invoke(app, ["respond", "--help"])
    assert outcome.exit_code == 0
    assert "--dry-run" in outcome.stdout
