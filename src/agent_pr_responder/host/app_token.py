"""Ask GitHub for an app's tokens (slice 110 design, D5).

The only module that signs with the app's key and the only one that calls the
host without `gh`: GitHub takes the signed key as a bearer header only, and `gh`
would put that header on a command line, where other users can read it.
"""

from __future__ import annotations

import logging
from collections.abc import Callable, Mapping
from contextlib import AbstractContextManager
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import StrEnum
from http.client import HTTPException
from typing import Protocol, cast
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import HTTPRedirectHandler, Request, build_opener

import jwt
from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, ValidationError

from agent_pr_responder.config import AppConfig
from agent_pr_responder.errors import HostError
from agent_pr_responder.host.app_key import AppKey
from agent_pr_responder.host.gh_runner import GH_TIMEOUT_SECONDS
from agent_pr_responder.validation_message import describe_validation_error

logger = logging.getLogger(__name__)

SIGNING_ALGORITHM = "RS256"
# GitHub refuses a signed key that lasts longer than ten minutes. The start lies
# back a little, for a host whose clock is behind this machine's.
SIGNED_KEY_LIFETIME = timedelta(minutes=9)
SIGNED_KEY_BACKDATE = timedelta(minutes=1)

API_VERSION = "2022-11-28"
STATUS_UNAUTHORIZED = 401
STATUS_NOT_FOUND = 404
STATUS_UNPROCESSABLE = 422


class TokenPurpose(StrEnum):
    """What a token is for, which decides what it may do."""

    LIST = "list"
    FIX = "fix"


# The table of D5. GitHub adds reading a repository's metadata by itself.
PERMISSIONS: Mapping[TokenPurpose, Mapping[str, str]] = {
    TokenPurpose.LIST: {
        "contents": "read",
        "pull_requests": "write",
        "checks": "read",
        "statuses": "read",
    },
    TokenPurpose.FIX: {
        "contents": "write",
        "pull_requests": "write",
        "checks": "read",
        "statuses": "read",
    },
}


@dataclass(frozen=True)
class AppToken:
    """A token for one repository, and the time GitHub stops taking it."""

    value: str = field(repr=False)
    ends_at: datetime


class ApiResponse(Protocol):
    """What is read of an answer."""

    def read(self) -> bytes:
        """The whole body."""
        ...


class OpenRequest(Protocol):
    """Opens a request as `urllib.request.urlopen` does, errors included."""

    def __call__(
        self, request: Request, *, timeout: float
    ) -> AbstractContextManager[ApiResponse]:
        """Send `request` and give its answer."""
        ...


class _NoRedirect(HTTPRedirectHandler):
    """Follow no redirect: `urllib` would send the signed key along with it."""

    def redirect_request(self, *args: object, **kwargs: object) -> None:
        return None


def open_without_redirect(
    request: Request, *, timeout: float
) -> AbstractContextManager[ApiResponse]:
    """Send `request`; a redirect is an error with its status."""
    opener = build_opener(_NoRedirect)
    return cast(
        AbstractContextManager[ApiResponse], opener.open(request, timeout=timeout)
    )


class _Installation(BaseModel):
    model_config = ConfigDict(hide_input_in_errors=True)

    id: int


class _AccessToken(BaseModel):
    # An error of Pydantic's would otherwise show the answer, token and all.
    model_config = ConfigDict(hide_input_in_errors=True)

    token: str = Field(min_length=1)
    expires_at: AwareDatetime


class AppTokens:
    """Makes tokens of one app, each for one repository and purpose."""

    def __init__(
        self,
        app: AppConfig,
        key: AppKey,
        now: Callable[[], datetime],
        open_request: OpenRequest = open_without_redirect,
    ) -> None:
        """Sign with `key` for `app`; `now` gives the time, with a time zone."""
        self._app = app
        self._key = key
        self._now = now
        self._open = open_request

    def create(self, owner: str, name: str, purpose: TokenPurpose) -> AppToken:
        """A new token for the repository `owner/name` and nothing else.

        Raises:
            HostError: the app is not installed there, lacks a permission, or
                GitHub could not be asked. It names the call and holds no secret.
        """
        repository = f"{owner}/{name}"
        installation = self._call(
            f"the app's installation on {repository}",
            f"repos/{quote(owner, safe='')}/{quote(name, safe='')}/installation",
            None,
            _Installation,
            {STATUS_NOT_FOUND: f"the app {self._app.slug} is not installed there"},
        )
        permissions = PERMISSIONS[purpose]
        asked = ", ".join(f"{key}: {value}" for key, value in permissions.items())
        answer = self._call(
            f"a token for {repository} to {purpose}",
            f"app/installations/{installation.id}/access_tokens",
            _TokenRequest(repositories=[name], permissions=dict(permissions)),
            _AccessToken,
            {
                STATUS_UNPROCESSABLE: "the app may not have one of the permissions "
                f"asked for ({asked})"
            },
        )
        logger.info("got a token for %s to %s", repository, purpose)
        return AppToken(answer.token, answer.expires_at)

    def _call[ResponseT: BaseModel](
        self,
        name: str,
        path: str,
        body: BaseModel | None,
        model: type[ResponseT],
        meanings: Mapping[int, str],
    ) -> ResponseT:
        """Send one signed request: a POST with `body`, or a GET without one.

        Every error is raised without its cause, which can hold the answer.
        """
        request = Request(
            f"https://api.{self._app.host}/{path}",
            data=None if body is None else body.model_dump_json().encode(),
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self._sign()}",
                "Content-Type": "application/json",
                "User-Agent": "agent-pr-responder",
                "X-GitHub-Api-Version": API_VERSION,
            },
        )
        try:
            with self._open(request, timeout=GH_TIMEOUT_SECONDS) as response:
                content = response.read()
        except HTTPError as error:
            status = error.code
            error.close()
            meaning = {
                STATUS_UNAUTHORIZED: "GitHub does not take the app's key and client_id",
                **meanings,
            }.get(status)
            detail = "" if meaning is None else f": {meaning}"
            raise _failure(name, f"HTTP status {status}{detail}") from None
        except (OSError, HTTPException) as error:
            raise _failure(name, f"{type(error).__name__}: {error}") from None
        try:
            return model.model_validate_json(content)
        except ValidationError as error:
            described = describe_validation_error(error)
            raise _failure(name, f"unexpected answer: {described}") from None

    def _sign(self) -> str:
        """The app's key as a signed token of a few minutes."""
        now = self._now()
        claims = {
            "iss": self._app.client_id,
            "iat": now - SIGNED_KEY_BACKDATE,
            "exp": now + SIGNED_KEY_LIFETIME,
        }
        return jwt.encode(claims, self._key.private_key, algorithm=SIGNING_ALGORITHM)


class _TokenRequest(BaseModel):
    repositories: list[str]
    permissions: dict[str, str]


def _failure(name: str, reason: str) -> HostError:
    """The error of a call, logged where it happens, without a traceback."""
    message = f"asking GitHub for {name} failed: {reason}"
    logger.error("%s", message)
    return HostError(message)
