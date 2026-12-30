"""Where a pull request's settings come from (slice 110 design, D3)."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.end import end_pull_request
from agent_pr_responder.errors import (
    AgentPrResponderError,
    ConfigError,
    RepositoryNotConfiguredError,
)
from agent_pr_responder.host.port import Operator
from agent_pr_responder.participants import Participants
from agent_pr_responder.review_state import read_round_context
from agent_pr_responder.round_record import OutcomeResult, RoundState, find_round_record
from agent_pr_responder.settings_source import ConfigSettingsSource
from tests.support.config_text import repository_config, section
from tests.support.end_stage import EndStage
from tests.support.fixed_settings import FixedSettings
from tests.support.host_setup import REVIEWER
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.round_helpers import fixed_clock
from tests.support.run_stage import RUN_URL, RunStage, run_stage
from tests.support.workspace_setup import REF, pull_request

KEY = f"{REF.host}/{REF.owner}/{REF.repository}"
AGENT = "the-agent"
OWNER = "the-owner"


def write_section(path: Path, reviewer: str = REVIEWER, key: str = KEY) -> None:
    path.write_text(section(key, f'["{reviewer}"]'), encoding="utf-8")


def of_another_repository(path: Path) -> None:
    write_section(path, key="github.com/owner/other")


def not_toml(path: Path) -> None:
    path.write_text("not toml [", encoding="utf-8")


@pytest.mark.parametrize(
    ("prepare", "error"),
    [(of_another_repository, RepositoryNotConfiguredError), (not_toml, ConfigError)],
)
def test_a_refusal_comes_before_any_host_call(
    tmp_path: Path,
    prepare: Callable[[Path], None],
    error: type[AgentPrResponderError],
) -> None:
    path = tmp_path / "config.toml"
    prepare(path)
    host = RecordingHost(Operator(REF.host, "me"), pull_request("head"))

    with pytest.raises(error):
        read_round_context(RUN_URL, ConfigSettingsSource(path), host)

    assert host.calls == []


def test_a_changed_file_applies_to_the_next_question(tmp_path: Path) -> None:
    path = tmp_path / "config.toml"
    source = ConfigSettingsSource(path)
    host = RecordingHost(Operator(REF.host, "me"), pull_request("head"))

    write_section(path, "first")
    before = read_round_context(RUN_URL, source, host).repository.reviewers
    write_section(path, "second")
    after = read_round_context(RUN_URL, source, host).repository.reviewers

    assert (before, after) == (["first"], ["second"])


def test_one_person_has_both_roles_on_another_persons_pull_request(
    tmp_path: Path,
) -> None:
    path = tmp_path / "config.toml"
    write_section(path)
    request = replace(pull_request("head"), author_login=OWNER)
    host = RecordingHost(Operator(REF.host, "me"), request)

    context = read_round_context(RUN_URL, ConfigSettingsSource(path), host)

    assert context.participants == Participants(REF.host, "me", "me")
    assert [call.method for call in host.calls] == [
        HostMethod.IDENTIFY_OPERATOR,
        HostMethod.READ_PULL_REQUEST,
        HostMethod.READ_COMMENTS,
    ]


@pytest.fixture
def shared(tmp_path: Path) -> RunStage:
    """A stage where the agent writes and the pull request is another person's."""
    stage = run_stage(tmp_path)
    stage.host.operator = Operator(REF.host, AGENT)
    stage.host.pull_request = replace(stage.host.pull_request, author_login=OWNER)
    stage.settings = FixedSettings(
        AGENT, {REF.repository: repository_config([REVIEWER])}
    )
    return stage


def test_a_round_and_the_end_rule_on_another_persons_pull_request(
    shared: RunStage,
) -> None:
    shared.review()
    shared.answers(T1="rejected")

    run = shared.run(unattended=True)

    assert run.failure is None
    (round_,) = shared.rounds()
    assert round_.state is RoundState.FINISHED
    (record,) = shared.host.comments
    assert record.author_login == AGENT
    assert HostMethod.IDENTIFY_OPERATOR not in [c.method for c in shared.host.calls]

    EndStage(shared).readiness()
    ended = end_pull_request(
        RUN_URL,
        shared.settings,
        shared.host,
        shared.local.workspace,
        fixed_clock,
        dry_run=False,
    )

    assert ended.outcome is not None
    assert ended.outcome.result is OutcomeResult.READY
    lookup = find_round_record(
        shared.host.comments, Participants(REF.host, AGENT, OWNER)
    )
    assert lookup.record is not None and lookup.record.rounds[-1].outcome is not None
