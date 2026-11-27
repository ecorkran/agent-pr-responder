from collections.abc import Callable
from pathlib import Path

import pytest

from review_agent.errors import (
    ConfigError,
    RepositoryNotConfiguredError,
    ReviewAgentError,
    RoundRefusedError,
    TargetError,
)
from review_agent.host.github import PAGE_SIZE, GitHubHost
from review_agent.host.port import Operator
from review_agent.review_state import read_review_state
from tests.support.config_text import section
from tests.support.gh import recorded_calls
from tests.support.replaying_runner import ReplayingCommandRunner, failing_runner

URL = "https://github.com/cli/cli/pull/15081"
CONFIG = section("github.com/cli/cli", '["copilot-pull-request-reviewer"]')


def config_file(tmp_path: Path) -> Path:
    path = tmp_path / "config.toml"
    path.write_text(CONFIG, encoding="utf-8")
    return path


def test_recorded_state(tmp_path: Path) -> None:
    runner = ReplayingCommandRunner(recorded_calls())
    state = read_review_state(URL, config_file(tmp_path), GitHubHost(runner, PAGE_SIZE))
    assert state.operator == Operator("github.com", "operator-login")
    assert state.pull_request.url == URL
    assert state.round_record.record is None and state.round_record.error is None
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
    error: type[ReviewAgentError],
) -> None:
    host = GitHubHost(failing_runner(), PAGE_SIZE)
    with pytest.raises(error):
        read_review_state(url, make_path(tmp_path), host)


def test_before_findings_runs_after_round_record_and_before_threads(
    tmp_path: Path,
) -> None:
    runner = ReplayingCommandRunner(recorded_calls())
    calls_at_hook: list[int] = []

    def hook(*_: object) -> None:
        calls_at_hook.append(len(runner.calls))

    read_review_state(URL, config_file(tmp_path), GitHubHost(runner, PAGE_SIZE), hook)
    # viewer, pull request and comments are read before; the threads after.
    assert calls_at_hook == [3]
    runner.assert_all_called()


def test_before_findings_that_raises_stops_the_thread_read(tmp_path: Path) -> None:
    runner = ReplayingCommandRunner(recorded_calls())

    def refuse(*_: object) -> None:
        raise RoundRefusedError("refused")

    with pytest.raises(RoundRefusedError):
        read_review_state(
            URL, config_file(tmp_path), GitHubHost(runner, PAGE_SIZE), refuse
        )
    assert len(runner.calls) == 3
