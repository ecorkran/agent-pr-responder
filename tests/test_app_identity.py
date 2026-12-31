"""The app's name and what its commits are by (slice 110 design, D5)."""

from __future__ import annotations

import json

import pytest

from agent_pr_responder.errors import ConfigError, HostError
from agent_pr_responder.host.app_identity import read_app_identity
from agent_pr_responder.host.credentials import EnvironmentCredentials
from agent_pr_responder.workspace import CommitIdentity
from tests.support.app_api import SLUG, app_config
from tests.support.gh import result, viewer_argv
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner

BOT = f"{SLUG}[bot]"
CREDENTIALS = EnvironmentCredentials({"GH_TOKEN": "a-token"})


def viewer_call(login: str, host: str = "github.com") -> ExpectedCall:
    return ExpectedCall(
        viewer_argv(host), result(json.dumps({"data": {"viewer": {"login": login}}}))
    )


def account_call(
    stdout: str, returncode: int = 0, host: str = "github.com"
) -> ExpectedCall:
    argv = ["gh", "api", f"--hostname={host}", f"users/{SLUG}%5Bbot%5D"]
    return ExpectedCall(argv, result(stdout, returncode, "HTTP 502"))


@pytest.mark.parametrize("host", ["github.com", "example.ghe.com"])
def test_the_commits_of_an_app(host: str) -> None:
    account = json.dumps({"id": 42, "login": BOT, "type": "Bot"})
    runner = ReplayingCommandRunner(
        [viewer_call(BOT, host), account_call(account, host=host)]
    )
    assert read_app_identity(runner, CREDENTIALS, app_config(host)) == CommitIdentity(
        BOT, f"42+{BOT}@users.noreply.{host}"
    )
    runner.assert_all_called()
    assert all(call.env and call.env["GH_TOKEN"] == "a-token" for call in runner.calls)


# A person whose login is the slug is not the app either.
@pytest.mark.parametrize("login", ["another-app[bot]", SLUG])
def test_another_name_is_refused_by_both(login: str) -> None:
    runner = ReplayingCommandRunner([viewer_call(login)])
    with pytest.raises(ConfigError) as caught:
        read_app_identity(runner, CREDENTIALS, app_config())
    assert repr(SLUG) in str(caught.value) and repr(login) in str(caught.value)


@pytest.mark.parametrize(
    ("answer", "message"),
    [
        (account_call("", returncode=1), "HTTP 502"),
        (account_call("{}"), "id: Field required"),
        (account_call("<html>"), "Invalid JSON"),
    ],
)
def test_no_account_id_is_an_error(answer: ExpectedCall, message: str) -> None:
    runner = ReplayingCommandRunner([viewer_call(BOT), answer])
    with pytest.raises(HostError, match=message):
        read_app_identity(runner, CREDENTIALS, app_config())
