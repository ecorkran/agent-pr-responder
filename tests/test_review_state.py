from collections.abc import Callable
from pathlib import Path

import pytest

from review_agent.errors import (
    ConfigError,
    RepositoryNotConfiguredError,
    ReviewAgentError,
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
