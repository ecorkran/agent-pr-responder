"""The credentials every `gh` call is made with (slice 110 design, D5)."""

from __future__ import annotations

import contextlib
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

import pytest

from agent_pr_responder.errors import AgentPrResponderError
from agent_pr_responder.host.credentials import EnvironmentCredentials
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import HostPort, MergeMethod
from agent_pr_responder.process import GH_ENV_OVERRIDES, CommandResult, OsUser
from tests.support.gh import REF, result
from tests.support.workspace_setup import pull_request

TOKEN = "GH_TOKEN"
NO_REVIEW_REQUEST = (
    '{"data": {"repository": {"pullRequest": {"timelineItems": {"nodes": []}}}}}'
)


@dataclass
class EnvironmentRunner:
    """Records the environment of each call and answers with no review request."""

    environments: list[Mapping[str, str]] = field(
        default_factory=list[Mapping[str, str]]
    )
    arguments: list[list[str]] = field(default_factory=list[list[str]])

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
        assert env is not None
        self.environments.append(dict(env))
        self.arguments.append(list(argv))
        return result(NO_REVIEW_REQUEST)


class NumberedCredentials:
    """Credentials whose token is another one for each call."""

    def __init__(self) -> None:
        self.asked = 0

    def environment(self) -> dict[str, str]:
        self.asked += 1
        return {TOKEN: f"token-{self.asked}"}


# Each way the host port reaches `gh`: a read, a list read, the two listings, a
# mutation, a REST read, a review request (two reads and a command) and a merge.
CALLS: list[Callable[[HostPort], object]] = [
    lambda host: host.read_pull_request(REF),
    lambda host: host.read_comments(REF),
    lambda host: host.list_open_pull_requests(REF.host),
    lambda host: host.list_pull_requests(REF.host, "owner", "name", "author"),
    lambda host: host.read_merge_readiness(REF),
    lambda host: host.resolve_thread(REF, "T1"),
    lambda host: host.pushes_bring_review(pull_request("head")),
    lambda host: host.check_can_request_copilot(),
    lambda host: host.request_review(REF, "reviewer"),
    lambda host: host.merge(REF, MergeMethod.SQUASH, "head"),
]


def make_every_call(host: HostPort) -> None:
    """Make each call; the canned answer does not fit most of them."""
    for call in CALLS:
        with contextlib.suppress(AgentPrResponderError):
            call(host)


def test_the_environment_is_a_copy_of_what_is_held_now() -> None:
    held = {TOKEN: "first"}
    credentials = EnvironmentCredentials(held)

    credentials.environment()[TOKEN] = "changed by the caller"
    assert credentials.environment() == {TOKEN: "first"}

    held[TOKEN] = "second"
    assert credentials.environment() == {TOKEN: "second"}


def test_every_call_is_signed_in_by_the_hosts_credentials() -> None:
    runner = EnvironmentRunner()

    make_every_call(GitHubHost(runner, PAGE_SIZE, EnvironmentCredentials({TOKEN: "t"})))

    # The review request makes three calls, the others one each.
    assert len(runner.environments) == len(CALLS) + 2
    assert all(env == {TOKEN: "t", **GH_ENV_OVERRIDES} for env in runner.environments)


def test_two_hosts_never_use_each_others_credentials() -> None:
    runner = EnvironmentRunner()
    first = GitHubHost(runner, PAGE_SIZE, EnvironmentCredentials({TOKEN: "first"}))
    second = GitHubHost(runner, PAGE_SIZE, EnvironmentCredentials({TOKEN: "second"}))

    for host in (first, second, first):
        make_every_call(host)

    tokens = [env[TOKEN] for env in runner.environments]
    each = len(tokens) // 3
    assert tokens == ["first"] * each + ["second"] * each + ["first"] * each


def test_the_credentials_are_asked_for_each_call() -> None:
    runner = EnvironmentRunner()

    with pytest.raises(AgentPrResponderError):
        GitHubHost(runner, PAGE_SIZE, NumberedCredentials()).request_review(REF, "r")

    assert [env[TOKEN] for env in runner.environments] == [
        "token-1",
        "token-2",
        "token-3",
    ]
