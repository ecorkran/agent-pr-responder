import os

import pytest

from agent_pr_responder.errors import CommandStartError, CommandTimedOutError, HostError
from agent_pr_responder.host.gh_runner import GH_TIMEOUT_SECONDS
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.github_queries import (
    PULL_REQUEST_QUERY,
    REVIEW_THREADS_QUERY,
)
from agent_pr_responder.target import PullRequestRef
from tests.support.gh import REF, pull_request_argv, result, viewer_argv
from tests.support.pages import threads_page
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)

# Hand-written response: GraphQL reports an error with exit code 0.
ERRORS_EXIT_ZERO = '{"data": null, "errors": [{"message": "Something went wrong"}]}'


def host_with(*calls: ExpectedCall) -> tuple[GitHubHost, ReplayingCommandRunner]:
    runner = ReplayingCommandRunner(list(calls))
    return GitHubHost(runner, PAGE_SIZE), runner


def test_errors_with_exit_zero() -> None:
    host, _ = host_with(ExpectedCall(viewer_argv(), result(ERRORS_EXIT_ZERO)))
    with pytest.raises(HostError, match="viewer failed: Something went wrong"):
        host.identify_operator("github.com")


def test_errors_with_non_zero_exit() -> None:
    # Recorded: gh exits 1 for this response, with `gh: {message}` on stderr.
    not_found = result(
        load_fixture("pull-request-not-found.json"),
        1,
        load_fixture("pull-request-not-found.stderr.txt"),
    )
    ref = PullRequestRef("github.com", "cli", "cli", 99999999)
    host, _ = host_with(ExpectedCall(pull_request_argv(ref), not_found))
    with pytest.raises(HostError) as raised:
        host.read_pull_request(ref)
    assert "pull request failed: Could not resolve to a PullRequest" in str(
        raised.value
    )


def test_non_zero_exit_without_json() -> None:
    failed = result("", 4, "To get started with GitHub CLI, please run: gh auth login")
    host, _ = host_with(ExpectedCall(viewer_argv(), failed))
    with pytest.raises(HostError) as raised:
        host.identify_operator("github.com")
    message = str(raised.value)
    assert "gh failed reading viewer (exit 4)" in message
    assert "gh auth login" in message


def test_stdout_not_json() -> None:
    host, _ = host_with(ExpectedCall(viewer_argv(), result("<html>")))
    with pytest.raises(HostError, match="viewer: response is not JSON"):
        host.identify_operator("github.com")


@pytest.mark.parametrize(
    "error",
    [CommandStartError("cannot start gh"), CommandTimedOutError("gh timed out")],
)
def test_runner_errors_pass_through(
    error: CommandStartError | CommandTimedOutError,
) -> None:
    host, _ = host_with(ExpectedCall(viewer_argv(), error=error))
    with pytest.raises(type(error)) as raised:
        host.identify_operator("github.com")
    assert raised.value is error


def test_argv_for_numeric_repository_name() -> None:
    ref = PullRequestRef("github.com", "gabrielecirulli", "2048", 7)
    head = [
        "gh", "api", "graphql", "--hostname=github.com",
        "-f", f"query={REVIEW_THREADS_QUERY}",
        "-f", "owner=gabrielecirulli", "-f", "name=2048",
    ]  # fmt: skip
    typed = ["-F", "number=7", "-F", "pageSize=100"]
    host, runner = host_with(
        ExpectedCall(head + typed, result(threads_page([], True, "abc"))),
        ExpectedCall(
            head + ["-f", "cursor=abc"] + typed, result(threads_page([], False, None))
        ),
    )
    assert host.read_review_threads(ref) == []
    runner.assert_all_called()


def test_pull_request_argv_shape() -> None:
    host, runner = host_with(
        ExpectedCall(pull_request_argv(), result(load_fixture("pull-request.json")))
    )
    host.read_pull_request(REF)
    argv = runner.calls[0].argv
    assert argv[3] == "--hostname=github.com"
    assert argv[4:6] == ["-f", f"query={PULL_REQUEST_QUERY}"]


def test_env_and_timeout() -> None:
    host, runner = host_with(
        ExpectedCall(viewer_argv(), result(load_fixture("viewer.json")))
    )
    host.identify_operator("github.com")
    call = runner.calls[0]
    expected_env = {
        **os.environ,
        "GH_PROMPT_DISABLED": "1",
        "GH_NO_UPDATE_NOTIFIER": "1",
        "NO_COLOR": "1",
    }
    assert call.env == expected_env
    assert call.timeout == GH_TIMEOUT_SECONDS
