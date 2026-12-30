from collections.abc import Callable
from pathlib import Path

import pytest

from agent_pr_responder.errors import (
    AgentPrResponderError,
    ConfigError,
    RepositoryNotConfiguredError,
    TargetError,
)
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.participants import Participants
from agent_pr_responder.review_state import (
    read_findings,
    read_review_state,
    read_round_context,
)
from agent_pr_responder.settings_source import ConfigSettingsSource
from tests.support.config_text import section
from tests.support.gh import REF, recorded_calls
from tests.support.replaying_runner import ReplayingCommandRunner, failing_runner

URL = "https://github.com/cli/cli/pull/15081"
CONFIG = section("github.com/cli/cli", '["copilot-pull-request-reviewer"]')


def config_file(tmp_path: Path) -> Path:
    path = tmp_path / "config.toml"
    path.write_text(CONFIG, encoding="utf-8")
    return path


def settings_in(tmp_path: Path) -> ConfigSettingsSource:
    return ConfigSettingsSource(config_file(tmp_path))


def test_recorded_state(tmp_path: Path) -> None:
    runner = ReplayingCommandRunner(recorded_calls())
    state = read_review_state(URL, settings_in(tmp_path), GitHubHost(runner, PAGE_SIZE))
    context = state.context
    assert context.participants == Participants(
        "github.com", "operator-login", "operator-login"
    )
    assert context.pull_request.url == URL
    assert context.round_record.record is None and context.round_record.error is None
    assert len(state.selection.findings) == 2
    runner.assert_all_called()


def missing_file(tmp_path: Path) -> Path:
    return tmp_path / "missing.toml"


@pytest.mark.parametrize(
    ("url", "make_path", "error"),
    [
        ("not-a-url", config_file, TargetError),
        (URL, missing_file, ConfigError),
        (
            "https://github.com/astral-sh/uv/pull/1",
            config_file,
            RepositoryNotConfiguredError,
        ),
    ],
    ids=["invalid-url", "missing-config", "unconfigured"],
)
def test_refused_before_any_host_call(
    tmp_path: Path,
    url: str,
    make_path: Callable[[Path], Path],
    error: type[AgentPrResponderError],
) -> None:
    host = GitHubHost(failing_runner(), PAGE_SIZE)
    with pytest.raises(error):
        read_review_state(url, ConfigSettingsSource(make_path(tmp_path)), host)


def test_context_makes_the_viewer_pull_request_and_comment_reads(
    tmp_path: Path,
) -> None:
    runner = ReplayingCommandRunner(recorded_calls()[:3])
    context = read_round_context(
        URL, settings_in(tmp_path), GitHubHost(runner, PAGE_SIZE)
    )
    assert context.ref == REF
    assert context.participants == Participants(
        "github.com", "operator-login", "operator-login"
    )
    assert context.pull_request.url == URL
    assert context.round_record.record is None
    assert context.repository.reviewers == ["copilot-pull-request-reviewer"]
    runner.assert_all_called()


def test_findings_make_only_the_threads_read(tmp_path: Path) -> None:
    context = read_round_context(
        URL,
        settings_in(tmp_path),
        GitHubHost(ReplayingCommandRunner(recorded_calls()[:3]), PAGE_SIZE),
    )
    runner = ReplayingCommandRunner(recorded_calls()[3:])
    selection = read_findings(context, GitHubHost(runner, PAGE_SIZE))
    assert len(selection.findings) == 2
    runner.assert_all_called()
