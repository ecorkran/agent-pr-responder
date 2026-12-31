"""GitHub's two app calls, answered in a test."""

from __future__ import annotations

import io
import json
from collections.abc import Generator, Mapping
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from email.message import Message
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request

from agent_pr_responder.config import AppConfig
from agent_pr_responder.host.app_key import AppKey
from agent_pr_responder.host.app_token import AppTokens
from tests.support.app_keys import pem, rsa_key

SLUG = "example-app"
CLIENT_ID = "Iv0.example"
INSTALLATION_ID = 7
TOKEN_LIFETIME = timedelta(hours=1)
APP_NOW = datetime(2026, 11, 30, 12, 0, tzinfo=UTC)


def app_config(host: str = "github.com") -> AppConfig:
    """An app's configuration with no real name in it."""
    return AppConfig(
        host=host,
        slug=SLUG,
        client_id=CLIENT_ID,
        private_key_file=Path("/keys/app.pem"),
    )


def app_key() -> AppKey:
    """The test run's key as the instance holds it."""
    return AppKey(rsa_key(), tuple(pem().decode().splitlines()))


def http_error(status: int, body: str = "{}") -> HTTPError:
    """GitHub's refusal of a request."""
    return HTTPError(
        "https://api.invalid/", status, "refused", Message(), io.BytesIO(body.encode())
    )


@dataclass
class AppApi:
    """Answers the installation lookup and the token request, and records both.

    Each token is a new one that names its repository and permissions. What is
    in `installation` or `token` is raised or answered instead.
    """

    installation: Exception | bytes | None = None
    token: Exception | bytes | None = None
    # What only the lookup of the repository with this name raises.
    installation_errors: dict[str, Exception] = field(
        default_factory=dict[str, Exception]
    )
    now: datetime = APP_NOW
    requests: list[Request] = field(default_factory=list[Request])
    timeouts: list[float] = field(default_factory=list[float])
    given: list[str] = field(default_factory=list[str])

    @contextmanager
    def open(self, request: Request, *, timeout: float) -> Generator[io.BytesIO]:
        """Answer as `urlopen` does."""
        self.requests.append(request)
        self.timeouts.append(timeout)
        is_token = request.full_url.endswith("/access_tokens")
        answer = self.token if is_token else self.installation
        if not is_token:
            name = request.full_url.split("/")[-2]
            answer = self.installation_errors.get(name, answer)
        if isinstance(answer, Exception):
            raise answer
        if answer is None:
            answer = self._token(request) if is_token else self._installation()
        yield io.BytesIO(answer)

    def tokens(self, app: AppConfig | None = None) -> AppTokens:
        """The tokens of the test's app, asked of this API."""
        return AppTokens(app or app_config(), app_key(), lambda: self.now, self.open)

    def _installation(self) -> bytes:
        return json.dumps({"id": INSTALLATION_ID, "app_slug": SLUG}).encode()

    def _token(self, request: Request) -> bytes:
        body = request_body(request)
        (name,) = body["repositories"]
        contents = body["permissions"]["contents"]
        token = f"ghs_{name}-{contents}-{len(self.given) + 1}"
        self.given.append(token)
        ends = self.now + TOKEN_LIFETIME
        return json.dumps({"token": token, "expires_at": ends.isoformat()}).encode()


def request_body(request: Request) -> Mapping[str, dict[str, str]]:
    """The JSON a request carries."""
    assert isinstance(request.data, bytes)
    return json.loads(request.data)
