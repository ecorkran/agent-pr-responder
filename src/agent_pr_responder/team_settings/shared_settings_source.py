"""The settings of a shared instance: its own file and each repository's (D3)."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from agent_pr_responder.config import AppConfig, SharedConfig, repository_key
from agent_pr_responder.errors import RepositoryNotConfiguredError, SettingsError
from agent_pr_responder.host.port import HostPort, Operator
from agent_pr_responder.participants import Authored, Participants
from agent_pr_responder.settings_source import (
    FixSettings,
    ListSettings,
    OffSettings,
    PullRequestSettings,
)
from agent_pr_responder.target import RepositoryRef
from agent_pr_responder.team_settings.parse_team_file import parse_team_file
from agent_pr_responder.team_settings.resolve_settings import (
    check_team_file,
    resolve_settings,
)
from agent_pr_responder.team_settings.team_file import SETTINGS_PATH, TeamFile

LoadShared = Callable[[], tuple[AppConfig, SharedConfig]]


class SharedSettingsSource:
    """A `SettingsSource` over the configuration and the teams' files."""

    def __init__(self, config_path: Path, load: LoadShared) -> None:
        """Ask `load` at each question, so a change of the file applies at once.

        `config_path` is for messages.
        """
        self._config_path = config_path
        self._load = load

    def for_repository(self, ref: RepositoryRef) -> SharedRepositorySettings:
        """The repository's settings; its own file is read when first needed.

        Raises:
            ConfigError: the configuration cannot be read.
            RepositoryNotConfiguredError: it does not name the repository.
        """
        app, service = self._load()
        key = repository_key(ref)
        if service.repository(key) is None:
            raise RepositoryNotConfiguredError(
                f"configuration {self._config_path} has no section "
                f'shared.repositories."{key}"'
            )
        return SharedRepositorySettings(ref, app, service)


class SharedRepositorySettings:
    """`RepositorySettings` of one repository, for one poll or one command."""

    def __init__(
        self, ref: RepositoryRef, app: AppConfig, service: SharedConfig
    ) -> None:
        """Hold what the service decides; the team's file is not read yet."""
        self._ref = ref
        self._app = app
        self._service = service
        self._team: TeamFile | None = None

    def read_writer(self, host: HostPort) -> Operator:
        """The app, by its slug, as the authors of comments are named."""
        return Operator(host=self._app.host, login=self._app.slug)

    def use_team_file(self, text: str) -> None:
        """Go by this text of the team's file, which the caller has just read.

        Raises:
            SettingsError: the file is invalid, or asks for what this instance
                does not have.
        """
        team = parse_team_file(text)
        check_team_file(self._service, team)
        self._team = team

    def for_pull_request(
        self, writer: Operator, pull_request: Authored, host: HostPort
    ) -> PullRequestSettings:
        """The settings of `pull_request` by its author.

        Raises:
            HostError and the command errors: the team's file cannot be read.
            SettingsError: there is none, it is invalid, or the author's model
                is not offered.
        """
        if self._team is None:
            ref = self._ref
            text = host.read_settings_file(
                ref.host, ref.owner, ref.repository, SETTINGS_PATH
            )
            if text is None:
                raise SettingsError(no_settings_file(ref))
            self.use_team_file(text)
        # `use_team_file` has set it, or raised.
        assert self._team is not None
        participants = Participants(
            host=writer.host,
            writer=writer.login,
            owner=pull_request.author_login,
            writer_is_app=True,
            owner_is_app=pull_request.author_is_bot,
        )
        settings = resolve_settings(self._service, self._team, pull_request)
        return PullRequestSettings(participants, settings)


class KnownSettings:
    """A `SettingsSource` that answers for one repository with a file it was given.

    One poll decides by it. A job asks the instance's source, which reads the
    file again.
    """

    def __init__(self, settings: SharedRepositorySettings, text: str) -> None:
        """Hold the repository's settings with this text of the team's file.

        Raises:
            SettingsError: as `SharedRepositorySettings.use_team_file` says.
        """
        settings.use_team_file(text)
        self._settings = settings

    def for_repository(self, ref: RepositoryRef) -> SharedRepositorySettings:
        """The repository's settings, without a read."""
        return self._settings

    def mode_of(
        self, pull_request: Authored, host: HostPort
    ) -> OffSettings | ListSettings | FixSettings:
        """What applies to `pull_request`; `host` is not asked.

        Raises:
            SettingsError: the author's model is not offered.
        """
        writer = self._settings.read_writer(host)
        return self._settings.for_pull_request(writer, pull_request, host).settings


def no_settings_file(ref: RepositoryRef) -> str:
    """What is said of a repository whose team has not set it up yet."""
    return (
        f"{ref.host}/{ref.owner}/{ref.repository} has no {SETTINGS_PATH} on its "
        "default branch"
    )
