"""Secrets are removed from what commands print (slice 110 design, D5)."""

from __future__ import annotations

import json
import logging
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

import pytest

from agent_pr_responder.errors import ConfigError, HostError
from agent_pr_responder.host.app_key import read_app_key
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.process import (
    CommandResult,
    OsUser,
    RedactingRunner,
    SecretRegister,
    SubprocessCommandRunner,
)
from agent_pr_responder.process.redacting_runner import REMOVED_SECRET
from agent_pr_responder.respond_report import render_respond_report
from agent_pr_responder.round import run_round
from agent_pr_responder.worker import ProcessWorker
from agent_pr_responder.worker.process_worker import child_argv
from agent_pr_responder.worker.worker_response import WorkerResponse
from tests.support.app_keys import pem, write_key
from tests.support.gh import REF, pull_request_argv, result
from tests.support.recording_runner import RecordingRunner
from tests.support.replaying_runner import (
    ExpectedCall,
    RecordedCall,
    ReplayingCommandRunner,
)
from tests.support.round_helpers import fixed_clock, open_thread
from tests.support.run_stage import RUN_URL, run_stage
from tests.support.scripted_worker import answer_message

SECRET = "ghs_0123456789"


def runner_with(*values: str) -> tuple[RedactingRunner, SecretRegister]:
    secrets = SecretRegister()
    for value in values:
        secrets.add(value, "a test")
    return RedactingRunner(SubprocessCommandRunner(), secrets), secrets


def shell(runner: RedactingRunner, script: str) -> CommandResult:
    return runner.run(["sh", "-c", script], timeout=10)


def test_a_secret_is_removed_from_both_streams_each_time() -> None:
    runner, _ = runner_with(SECRET)
    printed = shell(runner, f"echo a {SECRET} b{SECRET}; echo {SECRET} >&2; exit 3")
    assert printed == CommandResult(
        3, f"a {REMOVED_SECRET} b{REMOVED_SECRET}\n", f"{REMOVED_SECRET}\n"
    )


def test_a_secret_added_later_is_removed() -> None:
    runner, secrets = runner_with()
    assert shell(runner, f"echo {SECRET}").stdout == f"{SECRET}\n"
    secrets.add(SECRET, "a test")
    assert shell(runner, f"echo {SECRET}").stdout == f"{REMOVED_SECRET}\n"


def test_a_secret_inside_a_longer_one_leaves_nothing_of_it() -> None:
    runner, _ = runner_with(SECRET, f"{SECRET}-and-more")
    assert shell(runner, f"echo {SECRET}-and-more").stdout == f"{REMOVED_SECRET}\n"


@pytest.mark.parametrize("value", ["", "1234567"])
def test_a_short_secret_is_refused_by_the_name_of_its_source(value: str) -> None:
    with pytest.raises(ConfigError, match="^MODEL_KEY holds a secret") as caught:
        SecretRegister().add(value, "MODEL_KEY")
    assert not value or value not in str(caught.value)


def test_every_line_of_a_key_is_removed(tmp_path: Path) -> None:
    path = write_key(tmp_path / "app.pem")
    secrets = SecretRegister()
    read_app_key(path).hide_in(secrets, path)
    first, *body, last = pem().decode().splitlines()
    cleaned = secrets.clean("\n".join([first, *body, last])).splitlines()
    assert (cleaned[0], cleaned[-1]) == (first, last)
    # A short rest before the last line is not looked for.
    assert all(
        shown == REMOVED_SECRET or len(line) < 8
        for line, shown in zip(body, cleaned[1:-1], strict=True)
    )


@dataclass
class ModelRunner(RecordingRunner):
    """Answers for the worker's child, which would call a model."""

    messages: list[str] = field(default_factory=list[str])

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
        run_as: OsUser | None = None,
    ) -> CommandResult:
        if list(argv) != child_argv():
            return super().run(
                argv, timeout=timeout, env=env, cwd=cwd, stdin_text=stdin_text
            )
        assert cwd is not None and stdin_text is not None
        self.calls.append(RecordedCall(list(argv), timeout, None, cwd, stdin_text))
        with (cwd / "file.txt").open("a", encoding="utf-8") as file:
            file.write("fixed\n")
        response = WorkerResponse(final_message=self.messages.pop(0))
        return result(response.model_dump_json(), stderr=f"used {SECRET}")


def test_no_output_of_a_round_shows_a_secret(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    """A check prints one and fails at first, and the worker repeats it."""
    caplog.set_level(logging.DEBUG)
    held, failed_once = tmp_path / "held", tmp_path / "failed-once"
    held.write_text(f"{SECRET}\n", encoding="utf-8")
    script = f"cat {held}; test -e {failed_once} || {{ touch {failed_once}; exit 1; }}"
    message = answer_message(T1=("fixed", f"the token is {SECRET}"))
    model = ModelRunner(messages=[message, message])
    secrets = SecretRegister()
    secrets.add(SECRET, "a test")
    stage = run_stage(tmp_path, RedactingRunner(model, secrets))
    text = stage.config.read_text(encoding="utf-8")
    checks = json.dumps([["sh", "-c", script]])
    stage.config.write_text(text.replace('[["true"]]', checks), encoding="utf-8")
    stage.review()
    stage.host.threads.append(open_thread("T1"))

    run = run_round(
        RUN_URL,
        stage.settings,
        stage.host,
        stage.local.workspace,
        ProcessWorker(),
        fixed_clock,
        dry_run=False,
        unattended=False,
    )

    assert run.failure is None and not model.messages
    prompts = [call.stdin_text or "" for call in model.calls]
    written = repr([call.arguments for call in stage.host.writes()])
    # The mark shows that the secret would have been there.
    assert REMOVED_SECRET in "".join(prompts) and REMOVED_SECRET in written
    shown = "".join([render_respond_report(run), caplog.text, written, *prompts])
    assert SECRET not in shown


def test_a_host_error_does_not_show_a_secret() -> None:
    secrets = SecretRegister()
    secrets.add(SECRET, "a test")
    refusal = result("", returncode=1, stderr=f"bad credentials: {SECRET}")
    gh = ReplayingCommandRunner([ExpectedCall(pull_request_argv(), refusal)])
    with pytest.raises(HostError) as caught:
        GitHubHost(RedactingRunner(gh, secrets), PAGE_SIZE).read_pull_request(REF)
    assert f"bad credentials: {REMOVED_SECRET}" in str(caught.value)
