"""Whether the installed `gh` can ask Copilot for a review."""

from pathlib import Path

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.process import CommandResult
from tests.support.gh import gh_env, result
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner

RECORDED = Path(__file__).parent / "fixtures" / "gh-version.txt"
UBUNTU = "gh version 2.46.0 (2025-12-13 Ubuntu 2.46.0-4)\n"


def check(answer: CommandResult) -> None:
    runner = ReplayingCommandRunner([ExpectedCall(["gh", "--version"], answer)])
    try:
        GitHubHost(runner, PAGE_SIZE).check_can_request_copilot()
    finally:
        runner.assert_all_called()
        assert runner.calls[0].env == gh_env()


@pytest.mark.parametrize(
    "output",
    [
        RECORDED.read_text(encoding="utf-8"),
        "gh version 2.88.0 (2026-03-10)\n",
        "gh version 3.0.0 (2027-01-01)\n",
    ],
)
def test_new_enough(output: str) -> None:
    check(result(output))


@pytest.mark.parametrize("output", [UBUNTU, "gh version 2.87.9 (2026-02-18)\n"])
def test_too_old_names_both_versions_and_the_key(output: str) -> None:
    with pytest.raises(HostError) as raised:
        check(result(output))
    message = str(raised.value)
    assert output.split()[2].rsplit(".", 1)[0] in message
    assert "2.88" in message
    assert "`request_review = false`" in message


def test_unreadable_version_says_what_to_do() -> None:
    with pytest.raises(HostError, match="cannot read the gh version") as raised:
        check(result("gh version DEV\n"))
    message = str(raised.value)
    assert "gh version DEV" in message
    assert "2.88" in message
    assert "`request_review = false`" in message


def test_a_failing_gh_is_reported() -> None:
    with pytest.raises(HostError, match="exit 1.*broken"):
        check(result("", 1, "broken"))
