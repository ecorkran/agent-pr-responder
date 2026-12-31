"""Where a pull request's settings come from (slice 110 design, D3)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from agent_pr_responder.config import (
    RepositoryConfig,
    WorkerConfig,
    load_config,
    lookup_repository,
)
from agent_pr_responder.host.port import HostPort, Operator
from agent_pr_responder.participants import Authored, Participants
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.target import PullRequestRef


@dataclass(frozen=True)
class OffSettings:
    """Nothing is done with the pull request, and why."""

    reason: str


@dataclass(frozen=True)
class ListSettings:
    """What judging the findings needs to know, and nothing about fixing."""

    reviewers: tuple[str, ...]
    worker: WorkerConfig
    instructions: PersonInstructions | None
    crashed_run_age_seconds: int


@dataclass(frozen=True)
class FixSettings:
    """What a round and the end rule need to know."""

    repository: RepositoryConfig
    instructions: PersonInstructions | None = None


def describe_no_round(settings: OffSettings | ListSettings) -> str:
    """Why a pull request with these settings gets no round."""
    if isinstance(settings, OffSettings):
        return f"nothing is done with it: {settings.reason}"
    return "its findings are listed, not fixed"


@dataclass(frozen=True)
class PullRequestSettings:
    """Who takes part in one pull request, and what is done with it."""

    participants: Participants
    settings: OffSettings | ListSettings | FixSettings


class RepositorySettings(Protocol):
    """One repository's settings, from which each pull request gets its own."""

    def read_writer(self, host: HostPort) -> Operator:
        """The account the agent writes as in this repository.

        Raises:
            HostError and the command errors, where the host must be asked.
        """
        ...

    def for_pull_request(
        self, writer: Operator, pull_request: Authored, host: HostPort
    ) -> PullRequestSettings:
        """The settings of `pull_request`, which can depend on who opened it.

        Raises:
            SettingsError, HostError and the command errors, where the
                repository has a file of its own.
        """
        ...


class SettingsSource(Protocol):
    """The only way to get the settings of a pull request."""

    def for_repository(self, ref: PullRequestRef) -> RepositorySettings:
        """The settings of the repository of `ref`, read now.

        Raises, before any host call:
            ConfigError: the configuration cannot be read.
            RepositoryNotConfiguredError: it does not name the repository.
        """
        ...


class ConfigSettingsSource:
    """One person's settings: the sections of the configuration file."""

    def __init__(self, config_path: Path) -> None:
        """Read `config_path` at each question, so a change applies at once."""
        self._config_path = config_path

    def for_repository(self, ref: PullRequestRef) -> RepositorySettings:
        """The repository's section.

        Raises:
            ConfigError, RepositoryNotConfiguredError: as the protocol says.
        """
        config = load_config(self._config_path)
        return _SectionSettings(
            ref.host, lookup_repository(config, ref, self._config_path)
        )


@dataclass(frozen=True)
class _SectionSettings:
    """One section: the same settings for every pull request, all of one person."""

    host: str
    section: RepositoryConfig

    def read_writer(self, host: HostPort) -> Operator:
        """The login signed in to the repository's host."""
        return host.identify_operator(self.host)

    def for_pull_request(
        self, writer: Operator, pull_request: Authored, host: HostPort
    ) -> PullRequestSettings:
        """The section, with the signed-in person in both roles."""
        return PullRequestSettings(
            Participants.for_one_person(writer), FixSettings(self.section)
        )
