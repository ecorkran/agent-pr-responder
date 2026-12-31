import json
import logging
import re
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from typer.testing import CliRunner, Result

from agent_pr_responder import instance
from agent_pr_responder.cli import app
from agent_pr_responder.errors import WorkerError
from agent_pr_responder.host.github import PAGE_SIZE
from agent_pr_responder.round import RoundRun, WriteKind, WrittenRound
from agent_pr_responder.round_record import (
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
    path = home / ".config" / "agent-pr-responder" / "config.toml"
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
        "author": {"__typename": "User", "login": OPERATOR},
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
        (
            changed_pull_request(author={"__typename": "User", "login": "someone"}),
            "opened by someone",
        ),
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
    state_dir = tmp_path / "state" / "agent-pr-responder"
    assert [path.name for path in state_dir.iterdir()] == ["lock"]


def test_nothing_to_answer(tmp_path: Path) -> None:
    """The runner holds only reads, so a dry run that wrote would fail the replay."""
    write_config(tmp_path)
    runner = ReplayingCommandRunner(host_calls("abc", empty_threads()))
    outcome = respond(tmp_path, runner, URL, "--dry-run")
    assert outcome.exit_code == 0, outcome.stderr
    assert "Findings      nothing to answer" in outcome.stdout
    assert (
        "Would do      write the round record: round 1, finished, nothing to answer"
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
    monkeypatch: pytest.MonkeyPatch, given: RoundRun | BaseException
) -> list[object]:
    """Make `run_round` give `given`.

    The list collects each call's `(dry_run, unattended)`.
    """
    calls: list[object] = []

    def replaced(*_: object, **options: object) -> RoundRun:
        calls.append((options["dry_run"], options["unattended"]))
        logging.getLogger("agent_pr_responder.round").info(
            "worker: call 1 (answer): started"
        )
        if isinstance(given, BaseException):
            raise given
        return given

    monkeypatch.setattr(instance, "run_round", replaced)
    return calls


def dry_round(failure: WorkerError | None = None) -> RoundRun:
    round_ = prepared(the_answer=answer("rejected"), failure=failure)
    return round_run(repository(), round_)


def real_round(written: WrittenRound, failure: WorkerError | None = None) -> RoundRun:
    return replace(dry_round(), written=written, failure=failure)


def handed_off(reason: str) -> WrittenRound:
    return WrittenRound(writes=[WriteKind.HANDED_TO_PERSON], hand_off_reason=reason)


def test_prepared_round_is_printed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = replace_round(monkeypatch, dry_round())
    outcome = respond(tmp_path, failing_runner(), URL, "--dry-run")
    assert outcome.exit_code == 0, outcome.stderr
    assert calls == [(True, False)]
    assert "[1] T1  calc.py:4  rejected" in outcome.stdout
    assert "worker: call 1 (answer): started" in outcome.stderr


def test_failure_prints_the_report_then_the_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = replace_round(monkeypatch, dry_round(WorkerError("the model gave up")))
    outcome = respond(tmp_path, failing_runner(), URL, "--dry-run")
    assert calls == [(True, False)]
    assert outcome.exit_code == 1
    assert "handed to a person (the model gave up)" in outcome.stdout
    assert last_stderr_line(outcome) == "error: the model gave up"


def test_real_round_prints_what_it_did(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    written = WrittenRound(writes=[WriteKind.ROUND_STARTED, WriteKind.ROUND_FINISHED])
    calls = replace_round(monkeypatch, real_round(written))
    write_config(tmp_path)
    outcome = respond(tmp_path, failing_runner(), URL)
    assert outcome.exit_code == 0, outcome.stderr
    assert calls == [(False, False)]
    assert outcome.stdout.endswith(
        "Did\n"
        "  wrote the round record: round 1, started\n"
        "  wrote the round record: finished\n"
    )
    assert "worker: call 1 (answer): started" in outcome.stderr


def test_carried_failure_prints_the_report_then_the_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    failure = WorkerError("the model gave up")
    calls = replace_round(
        monkeypatch, real_round(handed_off("the model gave up"), failure=failure)
    )
    outcome = respond(tmp_path, failing_runner(), URL)
    assert calls == [(False, False)]
    assert outcome.exit_code == 1
    assert "handed to a person (the model gave up)" in outcome.stdout
    assert last_stderr_line(outcome) == "error: the model gave up"


def test_hand_off_by_verdict_exits_0(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = replace_round(monkeypatch, real_round(handed_off("T1 needs a person")))
    outcome = respond(tmp_path, failing_runner(), URL)
    assert calls == [(False, False)]
    assert outcome.exit_code == 0, outcome.stderr
    assert "handed to a person (T1 needs a person)" in outcome.stdout
    assert "error:" not in outcome.stderr


def test_ctrl_c_prints_no_report(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = replace_round(monkeypatch, KeyboardInterrupt())
    outcome = respond(tmp_path, failing_runner(), URL, "--dry-run")
    assert calls == [(True, False)]
    # Typer turns KeyboardInterrupt into Exit(130), the SIGINT convention.
    assert outcome.exit_code == 130
    assert outcome.stdout == ""
    assert "Traceback" not in outcome.stderr


def test_help_shows_dry_run() -> None:
    outcome = CliRunner().invoke(app, ["respond", "--help"])
    assert outcome.exit_code == 0
    # Typer colours the help in GitHub Actions, inside the option's name too.
    assert "--dry-run" in re.sub(r"\x1b\[[0-9;]*m", "", outcome.stdout)
