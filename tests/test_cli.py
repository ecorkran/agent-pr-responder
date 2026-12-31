import json
import subprocess
import sys
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import pytest
from typer.testing import CliRunner, Result

from agent_pr_responder.cli import app
from agent_pr_responder.errors import CommandStartError, CommandTimedOutError
from agent_pr_responder.host.github import PAGE_SIZE
from agent_pr_responder.process import CommandResult
from agent_pr_responder.round_record import (
    ROUND_RECORD_MARKER,
    SCHEMA_VERSION,
    Round,
    RoundRecord,
    RoundState,
    Verdict,
    render_round_record,
)
from tests.support.config_text import section
from tests.support.gh import (
    comments_argv,
    pull_request_argv,
    recorded_calls,
    result,
    viewer_argv,
)
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    failing_runner,
    load_fixture,
)

URL = "https://github.com/cli/cli/pull/15081"
CONFIG = section("github.com/cli/cli", '["copilot-pull-request-reviewer"]')


def write_config(home: Path) -> Path:
    path = home / ".config" / "agent-pr-responder" / "config.toml"
    path.parent.mkdir(parents=True)
    path.write_text(CONFIG, encoding="utf-8")
    return path


def invoke(home: Path, runner: ReplayingCommandRunner, *args: str) -> Result:
    return CliRunner().invoke(
        app, ["findings", *args], obj=runner, env={"HOME": str(home)}
    )


def last_stderr_line(outcome: Result) -> str:
    return outcome.stderr.strip().splitlines()[-1]


def test_full_output_on_recorded_data(tmp_path: Path) -> None:
    write_config(tmp_path)
    runner = ReplayingCommandRunner(recorded_calls())
    outcome = invoke(tmp_path, runner, URL)
    assert outcome.exit_code == 0, outcome.stderr
    assert f"Pull request  {URL}  (merged)" in outcome.stdout
    assert "Operator      operator-login on github.com" in outcome.stdout
    assert "Round record  none" in outcome.stdout
    assert "Findings: 2" in outcome.stdout
    assert "pkg/cmd/event/shared/hint.go:35" in outcome.stdout
    assert "pkg/cmd/run/view/hint.go:15" in outcome.stdout
    runner.assert_all_called()


def test_not_a_url(tmp_path: Path) -> None:
    write_config(tmp_path)
    outcome = invoke(tmp_path, failing_runner(), "not-a-url")
    assert outcome.exit_code == 1
    assert last_stderr_line(outcome).startswith("error:")


def test_unconfigured_repository_makes_no_call(tmp_path: Path) -> None:
    path = write_config(tmp_path)
    outcome = invoke(
        tmp_path, failing_runner(), "https://github.com/astral-sh/uv/pull/1"
    )
    assert outcome.exit_code == 1
    line = last_stderr_line(outcome)
    assert line.startswith("error:")
    assert str(path) in line
    assert 'repositories."github.com/astral-sh/uv"' in line


def test_no_configuration_file(tmp_path: Path) -> None:
    outcome = invoke(tmp_path, failing_runner(), URL)
    assert outcome.exit_code == 1
    line = last_stderr_line(outcome)
    assert line.startswith("error:")
    assert str(tmp_path / ".config" / "agent-pr-responder" / "config.toml") in line


def host_failure_cases() -> Iterator[tuple[ExpectedCall, str]]:
    # Recorded: the not-found response, with gh's exit code 1.
    not_found = result(
        load_fixture("pull-request-not-found.json"),
        1,
        load_fixture("pull-request-not-found.stderr.txt"),
    )
    yield (
        ExpectedCall(pull_request_argv(), not_found),
        "Could not resolve to a PullRequest",
    )
    # Hand-written: gh not signed in to the host.
    signed_out = result(
        "",
        4,
        "You are not logged into any GitHub hosts.\nTo log in, run: gh auth login",
    )
    yield (ExpectedCall(pull_request_argv(), signed_out), "not logged into any GitHub")
    yield (
        ExpectedCall(pull_request_argv(), error=CommandStartError("cannot start gh")),
        "cannot start gh",
    )
    yield (
        ExpectedCall(pull_request_argv(), error=CommandTimedOutError("gh timed out")),
        "gh timed out",
    )


@pytest.mark.parametrize(
    ("failing_call", "text"),
    list(host_failure_cases()),
    ids=["not-found", "signed-out", "start", "timeout"],
)
def test_host_failures(tmp_path: Path, failing_call: ExpectedCall, text: str) -> None:
    write_config(tmp_path)
    viewer = ExpectedCall(viewer_argv(), result(load_fixture("viewer.json")))
    outcome = invoke(tmp_path, ReplayingCommandRunner([viewer, failing_call]), URL)
    assert outcome.exit_code == 1
    line = last_stderr_line(outcome)
    assert line.startswith("error:") and text in line


def test_unreadable_round_record(tmp_path: Path) -> None:
    write_config(tmp_path)
    # Hand-written comments page: the operator's round record with broken JSON.
    body = f"{ROUND_RECORD_MARKER}\n<details>\n```json\n{{broken\n```\n</details>"
    node = {
        "id": "IC_1",
        "author": {"__typename": "User", "login": "operator-login"},
        "body": body,
        "createdAt": "2026-11-22T12:00:00Z",
        "url": f"{URL}#issuecomment-1",
    }
    connection = {
        "pageInfo": {"hasNextPage": False, "endCursor": None},
        "nodes": [node],
    }
    page = json.dumps(
        {"data": {"repository": {"pullRequest": {"comments": connection}}}}
    )
    calls = recorded_calls()
    calls[2] = ExpectedCall(comments_argv(PAGE_SIZE), result(page))
    outcome = invoke(tmp_path, ReplayingCommandRunner(calls), URL)
    assert outcome.exit_code == 1
    assert "Round record  error:" in outcome.stdout
    assert "Findings: 2" in outcome.stdout
    assert last_stderr_line(outcome).startswith("error: round record")


@pytest.mark.parametrize(
    "viewer_result",
    [
        # Hand-written: a response that fails validation, with an ESC character.
        result(
            json.dumps(
                {"data": {"viewer": {"__typename": "User", "login": ["\x1b[31mred"]}}}
            )
        ),
        # Hand-written: gh fails with an ESC sequence on stderr.
        result("", 1, "\x1b[31mboom\x1b[0m"),
    ],
    ids=["invalid-response", "stderr"],
)
def test_no_raw_escape_or_traceback(
    tmp_path: Path, viewer_result: CommandResult
) -> None:
    write_config(tmp_path)
    call = ExpectedCall(viewer_argv(), viewer_result)
    outcome = invoke(tmp_path, ReplayingCommandRunner([call]), URL)
    assert outcome.exit_code == 1
    assert "\x1b" not in outcome.stderr
    assert "Traceback" not in outcome.stderr
    assert last_stderr_line(outcome).startswith("error:")


def test_each_invocation_logs_once(tmp_path: Path) -> None:
    for _ in range(2):
        outcome = invoke(tmp_path, failing_runner(), URL)
        assert outcome.exit_code == 1
        assert outcome.stderr.count("agent_pr_responder.config.load: cannot read") == 1


def test_help_lists_findings() -> None:
    outcome = CliRunner().invoke(app, ["--help"])
    assert outcome.exit_code == 0
    assert "findings" in outcome.stdout


def test_report_errors_on_broken_pipe() -> None:
    # In a child process: the handler repoints fd 1, which pytest owns here.
    code = (
        "import os, sys, typer\n"
        "from agent_pr_responder.cli import report_errors\n"
        "try:\n"
        "    with report_errors():\n"
        "        raise BrokenPipeError\n"
        "except typer.Exit as exit_:\n"
        "    print(exit_.exit_code, sys.stdout.name == os.devnull, file=sys.stderr)\n"
        "print('swallowed by devnull')\n"
    )
    completed = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert completed.stderr.strip() == "1 True"
    assert completed.stdout == ""


def comment_node(number: int, author: str, body: str) -> dict[str, object]:
    return {
        "id": f"IC_{number}",
        "author": {"__typename": "User", "login": author},
        "body": body,
        "createdAt": "2026-11-22T12:00:00Z",
        "url": f"{URL}#issuecomment-{number}",
    }


def test_round_record_found_among_comments(tmp_path: Path) -> None:
    write_config(tmp_path)
    record = RoundRecord(
        schema_version=SCHEMA_VERSION,
        rounds=[
            Round(
                number=1,
                state=RoundState.FINISHED,
                review_id="PRR_kwDOAbc",
                head_before="aaa111",
                head_after="bbb222",
                verdicts={"PRRT_1": Verdict.FIXED, "PRRT_2": Verdict.REJECTED},
                started_at=datetime(2026, 11, 22, 12, 0, tzinfo=UTC),
            )
        ],
    )
    body = render_round_record(record)
    # Hand-written comments page: the operator's record, another author's
    # marked comment, and an operator comment mentioning the marker later on.
    nodes = [
        comment_node(1, "someone-else", body),
        comment_node(2, "Operator-Login", body.replace("\n", "\r\n")),
        comment_node(3, "operator-login", f"see below\n{ROUND_RECORD_MARKER}"),
    ]
    connection = {"pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": nodes}
    page = json.dumps(
        {"data": {"repository": {"pullRequest": {"comments": connection}}}}
    )
    calls = recorded_calls()
    calls[2] = ExpectedCall(comments_argv(PAGE_SIZE), result(page))
    outcome = invoke(tmp_path, ReplayingCommandRunner(calls), URL)
    assert outcome.exit_code == 0, outcome.stderr
    assert (
        "Round record  round 1  finished  review PRR_kwDOAbc  head aaa111 -> bbb222"
        "  fixed 1, rejected 1, needs_person 0"
    ) in outcome.stdout
    assert "Ignored       1 round-record comment by another author" in outcome.stdout
