"""An app's sign-in for one repository and purpose (slice 110 design, D5)."""

from __future__ import annotations

import os
from collections.abc import Callable, Collection, Mapping
from datetime import datetime, timedelta

from agent_pr_responder.host.app_token import AppToken
from agent_pr_responder.process import SecretRegister
from agent_pr_responder.workspace.constants import GIT_NETWORK_TIMEOUT_SECONDS

TOKEN_VARIABLE = "GH_TOKEN"
# The other variables `gh` takes a token from: a process's own would win or mix.
OTHER_TOKEN_VARIABLES = (
    "GITHUB_TOKEN",
    "GH_ENTERPRISE_TOKEN",
    "GITHUB_ENTERPRISE_TOKEN",
)
# A call started with a token must be able to finish with it.
RENEWAL_MARGIN = timedelta(minutes=5)
MINIMUM_REMAINING = timedelta(seconds=GIT_NETWORK_TIMEOUT_SECONDS) + RENEWAL_MARGIN


class AppCredentials:
    """`HostCredentials` of an app, whose token is replaced before it ends."""

    def __init__(
        self,
        make_token: Callable[[], AppToken],
        process_env: Mapping[str, str],
        left_out: Collection[str],
        now: Callable[[], datetime],
        secrets: SecretRegister,
    ) -> None:
        """Take tokens from `make_token`, which makes one for the same use each time.

        Each one goes into `secrets` before anything can be started with it.
        `left_out` names the variables of `process_env` that no call to the host
        may see: the model's sign-in.
        """
        self._make_token = make_token
        hidden = {TOKEN_VARIABLE, *OTHER_TOKEN_VARIABLES, *left_out}
        self._base = {
            name: value for name, value in process_env.items() if name not in hidden
        }
        self._now = now
        self._secrets = secrets
        self._token: AppToken | None = None

    def environment(self) -> dict[str, str]:
        """The process's environment, signed in as the app and as nobody else.

        Git reads no global or system configuration, which are a person's.

        Raises:
            HostError: a new token was needed and GitHub gave none.
        """
        if self._token is None or self._token.ends_at - self._now() < MINIMUM_REMAINING:
            token = self._make_token()
            self._secrets.add(token.value, TOKEN_VARIABLE)
            self._token = token
        return {
            **self._base,
            TOKEN_VARIABLE: self._token.value,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": os.devnull,
        }
