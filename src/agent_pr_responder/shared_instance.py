"""An instance that serves everyone, signed in as an app (slice 110 design)."""

from __future__ import annotations

import os
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime
from functools import partial
from pathlib import Path

from agent_pr_responder.config import (
    AppConfig,
    SharedConfig,
    config_path,
    load_config,
    repository_key,
)
from agent_pr_responder.errors import ConfigError, HostError, IsolationError
from agent_pr_responder.host.app_credentials import AppCredentials
from agent_pr_responder.host.app_identity import read_app_identity
from agent_pr_responder.host.app_key import read_app_key
from agent_pr_responder.host.app_token import AppTokens, OpenRequest, TokenPurpose
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.process import (
    CommandRunner,
    OsUser,
    RedactingRunner,
    SecretRegister,
    gh_config_directories,
)
from agent_pr_responder.target import PullRequestRef, clone_url
from agent_pr_responder.team_settings import SharedSettingsSource
from agent_pr_responder.worker_user import WORKER_USER_VARIABLE
from agent_pr_responder.workspace import CommitIdentity, Workspace, state_dir


@dataclass(frozen=True)
class RepositoryAccess:
    """One repository as one purpose reaches it: both sides use the same token."""

    host: HostPort
    workspace: Workspace


class SharedInstance:
    """Everything the shared work needs, checked when it is built.

    It keeps the `[app]` and `model_env` it started with, because the key and
    the environment were read then. The rest of the file is read again at each
    question.
    """

    def __init__(
        self,
        runner: CommandRunner,
        worker_user: OsUser | None,
        now: Callable[[], datetime],
        open_request: OpenRequest,
    ) -> None:
        """Start in the order of D10: nothing is asked of the host before the end.

        Raises:
            IsolationError: there is no worker user, or it reaches a sign-in or
                the app's key.
            ConfigError: the file or the key cannot be used, a variable of
                `model_env` is not set, or the app has another name.
            HostError and the command errors: the app's name cannot be read.
            WorkspaceError: the state directory cannot be made.
        """
        if worker_user is None:
            raise IsolationError(
                f"a shared instance runs other people's code, so it needs "
                f"{WORKER_USER_VARIABLE} to name the user that runs it: start it in "
                "the container"
            )
        self.config_path = config_path()
        self._app, service = load_config(self.config_path).shared_instance()
        self._model_names = service.model_env
        self._worker_user = worker_user
        self._now = now
        self._secrets = SecretRegister()
        self._runner = RedactingRunner(runner, self._secrets)
        self._check_isolation()
        key = read_app_key(self._app.private_key_file)
        key.hide_in(self._secrets, self._app.private_key_file)
        self._model_env = self._read_model_env()
        self._tokens = AppTokens(self._app, key, now, open_request)
        self._credentials: dict[tuple[str, TokenPurpose], AppCredentials] = {}
        self._accesses: dict[tuple[str, TokenPurpose], RepositoryAccess] = {}
        self._commit_identity = self._read_commit_identity(service)
        self.settings = SharedSettingsSource(self.config_path, self.load)

    def load(self) -> tuple[AppConfig, SharedConfig]:
        """The file as it is now.

        Raises:
            ConfigError: it cannot be used, or it changed what is read only when
                an instance starts.
        """
        app, service = load_config(self.config_path).shared_instance()
        if app != self._app or service.model_env != self._model_names:
            raise ConfigError(
                f"configuration {self.config_path} has another [app] or "
                "shared.model_env than this instance started with: restart it"
            )
        return app, service

    def access(self, ref: PullRequestRef, purpose: TokenPurpose) -> RepositoryAccess:
        """The host and the workspace for one repository and purpose.

        The same ones each time, so a token is used until it is about to end.
        """
        key = (repository_key(ref), purpose)
        if key not in self._accesses:
            credentials = self._credentials_for(ref.owner, ref.repository, purpose)
            self._accesses[key] = RepositoryAccess(
                GitHubHost(self._runner, PAGE_SIZE, credentials),
                Workspace(
                    self._runner,
                    state_dir(os.environ),
                    clone_url,
                    os.environ,
                    self._worker_user,
                    credentials=credentials,
                    commit_identity=self._commit_identity,
                    model_env=self._model_env,
                    home_per_job=True,
                ),
            )
        return self._accesses[key]

    def clear_jobs(self) -> None:
        """Remove what killed jobs left, before this instance starts its own.

        Raises:
            WorkspaceError: another run is in progress, or something stayed.
        """
        self._bare_workspace().clear_jobs()

    def _bare_workspace(self) -> Workspace:
        """A workspace for the steps that reach no host and run no job."""
        return Workspace(
            self._runner,
            state_dir(os.environ),
            clone_url,
            os.environ,
            self._worker_user,
            home_per_job=True,
        )

    def _check_isolation(self) -> None:
        workspace = self._bare_workspace()
        hidden: list[Path] = [
            workspace.home,
            self.config_path,
            self._app.private_key_file,
            *gh_config_directories(os.environ),
        ]
        workspace.check_isolation(hidden)

    def _read_model_env(self) -> Mapping[str, str]:
        """The model's sign-in, which no output may show from now on."""
        values: dict[str, str] = {}
        for name in self._model_names:
            value = os.environ.get(name)
            if not value:
                raise ConfigError(f"shared.model_env names {name}, which is not set")
            self._secrets.add(value, name)
            values[name] = value
        return values

    def _read_commit_identity(self, service: SharedConfig) -> CommitIdentity:
        """Check the app's name with the token of any repository that gives one.

        An app that was taken off one repository still serves the others.
        """
        failures: list[HostError] = []
        for key in sorted(service.repositories):
            _, owner, name = key.split("/")
            credentials = self._credentials_for(owner, name, TokenPurpose.LIST)
            try:
                return read_app_identity(self._runner, credentials, self._app)
            except HostError as error:
                # Logged where it was raised; the first one is raised below.
                failures.append(error)
        raise failures[0]

    def _credentials_for(
        self, owner: str, name: str, purpose: TokenPurpose
    ) -> AppCredentials:
        key = (f"{owner}/{name}".lower(), purpose)
        if key not in self._credentials:
            self._credentials[key] = AppCredentials(
                partial(self._tokens.create, owner, name, purpose),
                os.environ,
                self._model_names,
                self._now,
                self._secrets,
            )
        return self._credentials[key]
