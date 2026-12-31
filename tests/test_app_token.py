"""An app's tokens and the credentials made of them (slice 110 design, D5)."""

from __future__ import annotations

import http.client
import json
import logging
import os
import threading
import traceback
from collections.abc import Callable, Mapping
from datetime import timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from types import MappingProxyType
from urllib.error import HTTPError, URLError
from urllib.request import Request

import jwt
import pytest

from agent_pr_responder.errors import AgentPrResponderError, HostError
from agent_pr_responder.host.app_credentials import (
    MINIMUM_REMAINING,
    AppCredentials,
)
from agent_pr_responder.host.app_token import (
    AppToken,
    TokenPurpose,
    open_without_redirect,
)
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.process import SecretRegister
from agent_pr_responder.workspace import CommitIdentity
from tests.support.app_api import (
    APP_NOW,
    CLIENT_ID,
    INSTALLATION_ID,
    TOKEN_LIFETIME,
    AppApi,
    app_config,
    app_key,
    http_error,
    request_body,
)
from tests.support.app_keys import rsa_key
from tests.support.gh import REF
from tests.support.recording_runner import RecordingRunner, git_subcommand
from tests.support.run_stage import RunStage, run_stage
from tests.test_host_credentials import EnvironmentRunner, make_every_call

FIX, LIST = TokenPurpose.FIX, TokenPurpose.LIST
NOTHING: Mapping[str, str] = MappingProxyType({})


@pytest.mark.parametrize(
    ("host", "base"),
    [
        ("github.com", "https://api.github.com"),
        ("example.ghe.com", "https://api.example.ghe.com"),
    ],
)
def test_the_two_calls_of_a_token(host: str, base: str) -> None:
    api = AppApi()

    token = api.tokens(app_config(host)).create("owner", "name", FIX)

    assert token == AppToken("ghs_name-write-1", APP_NOW + TOKEN_LIFETIME)
    lookup, creation = api.requests
    assert (lookup.get_method(), lookup.full_url) == (
        "GET",
        f"{base}/repos/owner/name/installation",
    )
    assert (creation.get_method(), creation.full_url) == (
        "POST",
        f"{base}/app/installations/{INSTALLATION_ID}/access_tokens",
    )
    assert api.timeouts == [60, 60]


@pytest.mark.parametrize(("purpose", "contents"), [(LIST, "read"), (FIX, "write")])
def test_a_token_is_for_one_repository_and_purpose(
    purpose: TokenPurpose, contents: str
) -> None:
    api = AppApi()
    api.tokens().create("owner", "name", purpose)
    assert request_body(api.requests[1]) == {
        "repositories": ["name"],
        "permissions": {
            "contents": contents,
            "pull_requests": "write",
            "checks": "read",
            "statuses": "read",
        },
    }


def test_the_signed_key_names_the_app_and_ends_within_ten_minutes() -> None:
    api = AppApi()
    api.tokens().create("owner", "name", FIX)
    for request in api.requests:
        scheme, _, signed = (request.get_header("Authorization") or "").partition(" ")
        assert scheme == "Bearer"
        claims = jwt.decode(
            signed,
            rsa_key().public_key(),
            algorithms=["RS256"],
            options={"verify_exp": False, "verify_iat": False},
        )
        now = int(APP_NOW.timestamp())
        assert claims["iss"] == CLIENT_ID
        assert claims["iat"] < now < claims["exp"] <= now + 600


def answer(**fields: object) -> bytes:
    return json.dumps(fields).encode()


# A token GitHub gave in an answer that cannot be used otherwise.
LEAKED = "ghs_leaked"
FAILURES = [
    pytest.param(
        AppApi(installation=http_error(404)), "is not installed there", id="missing"
    ),
    pytest.param(
        AppApi(token=http_error(422, LEAKED)), "contents: write", id="permission"
    ),
    pytest.param(AppApi(installation=http_error(401)), "client_id", id="signature"),
    pytest.param(AppApi(token=http_error(502)), "HTTP status 502", id="status"),
    pytest.param(
        AppApi(installation=http_error(301)), "HTTP status 301", id="redirect"
    ),
    pytest.param(
        AppApi(token=URLError("no route to host")), "no route to host", id="network"
    ),
    pytest.param(
        AppApi(token=http.client.RemoteDisconnected("closed")), "closed", id="dropped"
    ),
    pytest.param(AppApi(token=TimeoutError("timed out")), "timed out", id="timeout"),
    pytest.param(
        AppApi(token=http.client.IncompleteRead(LEAKED.encode())),
        "IncompleteRead",
        id="cut",
    ),
    pytest.param(AppApi(token=b"<html>"), "Invalid JSON", id="not JSON"),
    pytest.param(AppApi(installation=b"{}"), "id: Field required", id="no id"),
    pytest.param(
        AppApi(token=answer(expires_at="2026-11-30T13:00:00Z")),
        "token: Field required",
        id="no token",
    ),
    pytest.param(
        AppApi(token=answer(token=LEAKED)), "expires_at: Field required", id="no end"
    ),
    pytest.param(
        AppApi(token=answer(token=LEAKED, expires_at="soon")),
        "expires_at",
        id="wrong end",
    ),
    pytest.param(
        AppApi(token=answer(token=LEAKED, expires_at="2026-11-30T13:00:00")),
        "expires_at",
        id="end without a zone",
    ),
]


@pytest.mark.parametrize(("api", "message"), FAILURES)
def test_a_failure_names_the_call_and_holds_no_secret(
    api: AppApi, message: str, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    api.requests.clear()

    with pytest.raises(HostError, match="asking GitHub for .* owner/name") as caught:
        api.tokens().create("owner", "name", FIX)

    assert message in str(caught.value)
    shown = "".join(traceback.format_exception(caught.value)) + caplog.text
    signed = [
        (request.get_header("Authorization") or "").removeprefix("Bearer ")
        for request in api.requests
    ]
    for secret in (LEAKED, *signed, *app_key().lines):
        assert secret and secret not in shown


def test_a_redirect_is_not_followed() -> None:
    """The signed key would go along to wherever the answer points."""
    asked: list[str] = []

    class Redirecting(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            asked.append(self.path)
            self.send_response(301)
            self.send_header("Location", "/elsewhere")
            self.end_headers()

        def log_message(self, format: str, *args: object) -> None:
            """Print nothing."""

    server = HTTPServer(("127.0.0.1", 0), Redirecting)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        request = Request(f"http://127.0.0.1:{server.server_port}/first")
        with pytest.raises(HTTPError) as caught:
            open_without_redirect(request, timeout=5)
        caught.value.close()
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
    assert caught.value.code == 301
    assert asked == ["/first"]


def credentials_of(
    api: AppApi,
    name: str = "name",
    purpose: TokenPurpose = FIX,
    env: Mapping[str, str] = NOTHING,
) -> AppCredentials:
    tokens = api.tokens()
    return AppCredentials(
        lambda: tokens.create("owner", name, purpose),
        env,
        (),
        lambda: api.now,
        SecretRegister(),
    )


def token_of(credentials: AppCredentials) -> str:
    return credentials.environment()["GH_TOKEN"]


def test_a_token_is_used_until_it_is_about_to_end() -> None:
    api = AppApi()
    credentials = credentials_of(api)
    assert token_of(credentials) == token_of(credentials) == "ghs_name-write-1"

    api.now = APP_NOW + TOKEN_LIFETIME - MINIMUM_REMAINING
    assert token_of(credentials) == "ghs_name-write-1"

    api.now += timedelta(seconds=1)
    assert token_of(credentials) == "ghs_name-write-2"
    assert token_of(credentials) == "ghs_name-write-2"


def test_repositories_and_purposes_share_no_token() -> None:
    api = AppApi()
    held = [
        credentials_of(api, name, purpose)
        for name in ("one", "two")
        for purpose in (LIST, FIX)
    ]
    assert [token_of(credentials) for credentials in held * 2] == [
        "ghs_one-read-1",
        "ghs_one-write-2",
        "ghs_two-read-3",
        "ghs_two-write-4",
    ] * 2


def test_the_environment_signs_in_as_the_app_only() -> None:
    process = {
        "PATH": "/bin",
        "GH_TOKEN": "person",
        "GITHUB_TOKEN": "person",
        "GH_ENTERPRISE_TOKEN": "person",
        "GITHUB_ENTERPRISE_TOKEN": "person",
        "MODEL_KEY": "model",
    }
    credentials = AppCredentials(
        lambda: AppToken("ghs_the-app", APP_NOW + TOKEN_LIFETIME),
        process,
        ["MODEL_KEY"],
        lambda: APP_NOW,
        SecretRegister(),
    )
    assert credentials.environment() == {
        "PATH": "/bin",
        "GH_TOKEN": "ghs_the-app",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": "/dev/null",
    }


def app_stage(tmp_path: Path, api: AppApi, runner: RecordingRunner) -> RunStage:
    """A round's stage whose workspace is signed in as the app."""
    stage = run_stage(
        tmp_path,
        runner,
        credentials=credentials_of(api, env=os.environ),
        commit_identity=CommitIdentity("app", "app@example.invalid"),
    )
    stage.review()
    stage.answers(T1="fixed")
    return stage


def refuse_new_tokens(api: AppApi) -> Callable[[object], None]:
    """Once the round's fetch is over, the token ends and GitHub gives no other."""

    def after_fetch(call: object) -> None:
        if api.given:
            api.now = APP_NOW + TOKEN_LIFETIME
            api.token = http_error(502)

    return after_fetch


@pytest.mark.parametrize("refused", [False, True], ids=["pushes", "fails"])
def test_no_command_line_of_a_round_holds_a_token(
    tmp_path: Path, refused: bool, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    api, runner = AppApi(), RecordingRunner()
    stage = app_stage(tmp_path, api, runner)
    if refused:
        runner.before_each = refuse_new_tokens(api)

    run = stage.run()

    pushes = [call for call in runner.git_calls() if git_subcommand(call) == "push"]
    if refused:
        # Nothing was pushed, and the round is a person's.
        assert isinstance(run.failure, AgentPrResponderError) and not pushes
        assert "HTTP status 502" in str(run.failure)
        assert stage.rounds()[-1].reason is not None
    else:
        assert run.failure is None and len(pushes) == 1
    written = repr([call.arguments for call in stage.host.writes()])
    shown = repr([call.argv for call in runner.calls]) + caplog.text + written
    assert api.given
    for secret in (*api.given, *app_key().lines):
        assert secret not in shown


def test_no_command_line_of_a_host_call_holds_a_token() -> None:
    api, runner = AppApi(), EnvironmentRunner()

    make_every_call(GitHubHost(runner, PAGE_SIZE, credentials_of(api)))

    (token,) = api.given
    assert {env["GH_TOKEN"] for env in runner.environments} == {token}
    assert token not in repr(runner.arguments)
    assert REF.repository in repr(runner.arguments)
