"""An instance that serves everyone, signed in as an app (slice 110 design)."""

from __future__ import annotations

import os
from collections.abc import Callable, Mapping
from datetime import datetime
from functools import partial
from pathlib import Path

from agent_pr_responder.config import (
    Config,
    SharedConfig,
    config_path,
    load_config,
    repository_key,
)
from agent_pr_responder.end import EndRun, end_pull_request
from agent_pr_responder.errors import (
    ConfigError,
    HostError,
    IsolationError,
    RepositoryNotConfiguredError,
    RoundRefusedError,
)
from agent_pr_responder.host.app_credentials import AppCredentials
from agent_pr_responder.host.app_identity import read_app_identity
from agent_pr_responder.host.app_key import read_app_key
from agent_pr_responder.host.app_token import AppTokens, OpenRequest, TokenPurpose
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.measure import Measure
from agent_pr_responder.process import (
    CommandRunner,
    OsUser,
    RedactingRunner,
    SecretRegister,
    gh_config_directories,
)
from agent_pr_responder.repository_access import RepositoryAccess
from agent_pr_responder.review_state import (
    ReviewState,
    read_review_state,
    read_settings,
)
from agent_pr_responder.settings_source import FixSettings, describe_no_round
from agent_pr_responder.shared_measure import collect_shared_measure
from agent_pr_responder.target import (
    RepositoryRef,
    clone_url,
    parse_pull_request_url,
)
from agent_pr_responder.team_settings import SharedSettingsSource
from agent_pr_responder.watch import Attended, LineLabel, Poller, SharedWatcher
from agent_pr_responder.watch.attend_shared import attend_shared, repository_work
from agent_pr_responder.work_limit import WorkStarts
from agent_pr_responder.worker import Worker
from agent_pr_responder.worker_user import WORKER_USER_VARIABLE
from agent_pr_responder.workspace import CommitIdentity, Workspace, state_dir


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
        self.starts = WorkStarts(state_dir(os.environ), now)
        self.settings = SharedSettingsSource(
            self.config_path, lambda: self.load_config().shared_instance()
        )

    def load_config(self) -> Config:
        """The file as it is now.

        Raises:
            ConfigError: it cannot be used, or it changed what is read only when
                an instance starts.
        """
        config = load_config(self.config_path)
        app, service = config.shared_instance()
        if app != self._app or service.model_env != self._model_names:
            raise ConfigError(
                f"configuration {self.config_path} has another [app] or "
                "shared.model_env than this instance started with: restart it"
            )
        return config

    def access(self, ref: RepositoryRef, purpose: TokenPurpose) -> RepositoryAccess:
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

    def read_review_state(self, url: str) -> ReviewState:
        """What `findings` shows, read with the token that cannot push."""
        host = self._reading_host(parse_pull_request_url(url))
        return read_review_state(url, self.settings, host)

    def respond(self, url: str, worker: Worker, *, dry_run: bool) -> Attended:
        """Do what the author chose, because a person asked for it now.

        Raises:
            RoundRefusedError: nothing is done with the author's pull requests.
        """
        ref = parse_pull_request_url(url)
        _, _, found = read_settings(url, self.settings, self._reading_host(ref))
        self.clear_jobs()
        work = repository_work(self, ref, self._daily_jobs(ref), worker, self._now)

        def say(label: LineLabel, text: str) -> None:
            """Print no line: the person reads the report."""

        return attend_shared(
            url, found.settings, self.settings, work, say, asked=True, dry_run=dry_run
        )

    def end(self, url: str, *, dry_run: bool) -> EndRun:
        """Apply the end rule that a person asked for.

        Raises:
            RoundRefusedError: the author's pull requests get no rounds. No token
                that can push was asked for.
        """
        ref = parse_pull_request_url(url)
        _, _, found = read_settings(url, self.settings, self._reading_host(ref))
        if not isinstance(found.settings, FixSettings):
            raise RoundRefusedError(f"{url}: {describe_no_round(found.settings)}")
        access = self.access(ref, TokenPurpose.FIX)
        return end_pull_request(
            url,
            self.settings,
            access.host,
            access.workspace,
            self._now,
            dry_run=dry_run,
        )

    def measure(self) -> Measure:
        """What `report` counts: everybody's recent pull requests."""
        app, service = self.load_config().shared_instance()
        return collect_shared_measure(app, service, self._reading_host, self._now())

    def watcher(
        self, worker: Worker, echo: Callable[[str], None], *, dry_run: bool
    ) -> Poller:
        """A watcher of every repository, after what killed jobs left is gone."""
        self.clear_jobs()
        return SharedWatcher(self, worker, self._now, echo, dry_run=dry_run)

    def _reading_host(self, ref: RepositoryRef) -> HostPort:
        return self.access(ref, TokenPurpose.LIST).host

    def _daily_jobs(self, ref: RepositoryRef) -> int:
        """The limit of a repository that the settings source has found."""
        _, service = self.load_config().shared_instance()
        section = service.repository(repository_key(ref))
        if section is None:
            raise RepositoryNotConfiguredError(
                f"{repository_key(ref)} was taken out of {self.config_path}"
            )
        return section.daily_jobs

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
