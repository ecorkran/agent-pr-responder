"""Polls of a shared instance while GitHub gives no token (slice 110, D5)."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.app_credentials import AppCredentials
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.process import SecretRegister
from agent_pr_responder.round_record import RoundState
from tests.support.app_api import AppApi, http_error
from tests.support.host_setup import recorded_rounds
from tests.support.recording_host import HostMethod
from tests.support.round_helpers import NOW
from tests.support.shared_text import SHARED_REPOSITORY
from tests.support.shared_watch import due, pushed, rounds_of, shared_stage
from tests.support.workspace_setup import parent_environment


class TokenStage:
    """A stage whose workspace signs in with tokens of an app's API."""

    def __init__(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        self.stage = shared_stage(tmp_path)
        self.api = AppApi(now=NOW)
        tokens = self.api.tokens()
        env = parent_environment(self.stage.local.global_config)
        credentials = AppCredentials(
            lambda: tokens.create("owner", "name", TokenPurpose.FIX),
            env,
            (),
            lambda: self.api.now,
            SecretRegister(),
        )
        monkeypatch.setattr(self.stage.local.workspace, "_credentials", credentials)


@pytest.fixture
def tokens(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> TokenStage:
    return TokenStage(tmp_path, monkeypatch)


@pytest.mark.parametrize(
    ("failure", "message"),
    [
        (http_error(502), "HTTP status 502"),
        (ConnectionResetError("reset by peer"), "reset by peer"),
        (TimeoutError("timed out"), "timed out"),
        (b"<html>", "Invalid JSON"),
    ],
    ids=["status", "dropped", "timeout", "not JSON"],
)
def test_a_token_refused_before_the_model_is_called_counts_nothing(
    tokens: TokenStage, failure: Exception | bytes, message: str
) -> None:
    stage = tokens.stage
    host = due(stage)
    tokens.api.token = failure

    assert stage.watcher().poll().failed

    # The fetch needs this workspace's first token. The host of the test still
    # takes the record; a real one would refuse it, and the review stay due.
    assert stage.worker.prompts == []
    assert stage.starts.count(SHARED_REPOSITORY) == 0
    (round_,) = recorded_rounds(host)
    assert round_.state is RoundState.HANDED_TO_PERSON
    assert round_.reason is not None and message in round_.reason


def test_a_token_refused_in_a_round_hands_it_to_a_person(tokens: TokenStage) -> None:
    stage = tokens.stage
    host = due(stage)
    (step,) = stage.worker.steps

    def run_out(path: Path) -> None:
        assert step.edit is not None
        step.edit(path)
        tokens.api.now = NOW.replace(hour=20)
        tokens.api.token = http_error(502)

    stage.worker.steps[0] = replace(step, edit=run_out)

    assert stage.watcher().poll().failed

    assert not pushed(stage, 1)
    assert rounds_of(host) == [RoundState.HANDED_TO_PERSON]


def test_a_round_that_can_write_nothing_more_is_closed_later(
    tokens: TokenStage,
) -> None:
    """The host refuses every write after the start was recorded."""
    stage = tokens.stage
    host = due(stage)
    for on_call in range(1, 6):
        host.fail(HostMethod.UPDATE_COMMENT, HostError("no token"), on_call=on_call)
        host.fail(HostMethod.READ_BRANCH_HEAD, HostError("no token"), on_call=on_call)
    watcher = stage.watcher()
    assert watcher.poll().failed
    assert rounds_of(host) == [RoundState.STARTED]

    host.failures.clear()
    stage.clock.advance(5 * 60 * 60)
    assert not watcher.poll().failed
    assert rounds_of(host) == [RoundState.HANDED_TO_PERSON]
