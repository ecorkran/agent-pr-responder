"""The whole configuration file."""

from __future__ import annotations

from typing import Self, cast

from pydantic import BaseModel, ConfigDict, field_validator, model_validator

from agent_pr_responder.config.app_config import AppConfig
from agent_pr_responder.config.repository_config import (
    MERGE_METHOD_KEY,
    MERGE_METHOD_VALUES,
    RepositoryConfig,
)
from agent_pr_responder.config.repository_keys import (
    check_repository_keys,
    lowercase_keys,
)
from agent_pr_responder.config.shared_config import (
    SHARED_KEY,
    SHARED_REPOSITORIES_KEY,
    SharedConfig,
)
from agent_pr_responder.config.watch_config import WatchConfig
from agent_pr_responder.errors import ConfigError
from agent_pr_responder.host.port import MergeMethod

REPOSITORIES_KEY = "repositories"
APP_KEY = "app"
SHARED_NOT_BUILT = f"the configuration has [{SHARED_KEY}]: that is not built yet"


class Config(BaseModel):
    """One person's repositories, or the tables of a shared instance.

    Repositories are keyed by lowercased `host/owner/name`.

    Keys are checked and sections validated as written, so errors name the key
    the person wrote; the mapping is lowercased after validation. A top-level
    `merge_method` is copied into each section that does not set its own.
    """

    model_config = ConfigDict(extra="forbid")

    repositories: dict[str, RepositoryConfig] | None = None
    shared: SharedConfig | None = None
    app: AppConfig | None = None
    watch: WatchConfig | None = None
    merge_method: MergeMethod | None = None

    @model_validator(mode="before")
    @classmethod
    def _inherit_merge_method(cls, data: object) -> object:
        if not isinstance(data, dict):
            return data
        table = cast(dict[str, object], data)
        default = table.get(MERGE_METHOD_KEY)
        sections = table.get(REPOSITORIES_KEY)
        # An invalid top-level value is reported once, at the top, not per section.
        if default not in MERGE_METHOD_VALUES or not isinstance(sections, dict):
            return table
        inherited = {
            key: _with_merge_method(section, default)
            for key, section in cast(dict[object, object], sections).items()
        }
        return {**table, REPOSITORIES_KEY: inherited}

    @field_validator("repositories", mode="before")
    @classmethod
    def _check_keys(cls, value: object) -> object:
        return check_repository_keys(value, REPOSITORIES_KEY)

    @field_validator("repositories")
    @classmethod
    def _lowercase_keys(
        cls, repositories: dict[str, RepositoryConfig]
    ) -> dict[str, RepositoryConfig]:
        return lowercase_keys(repositories)

    @model_validator(mode="after")
    def _check_kind(self) -> Self:
        """The file is one person's or shared, never both (slice 110, D1)."""
        if self.shared is None:
            if self.app is not None:
                raise ValueError(f"{APP_KEY} needs [{SHARED_KEY}]")
            if self.repositories is None:
                raise ValueError(
                    f"{REPOSITORIES_KEY} is missing, or {SHARED_KEY} for a shared "
                    "instance"
                )
            return self
        if self.repositories is not None:
            raise ValueError(
                f"{REPOSITORIES_KEY} and {SHARED_KEY} cannot stand in one file"
            )
        if self.app is None:
            raise ValueError(f"{SHARED_KEY} needs [{APP_KEY}]")
        if self.merge_method is not None:
            raise ValueError(
                f"{MERGE_METHOD_KEY} is each team's in a shared instance: it belongs "
                "in the repository's settings file"
            )
        for key in self.shared.repositories:
            if key.partition("/")[0].lower() != self.app.host:
                raise ValueError(
                    f'{SHARED_REPOSITORIES_KEY}."{key}" is not on {APP_KEY}.host, '
                    f"which is {self.app.host}"
                )
        return self

    def personal_repositories(self) -> dict[str, RepositoryConfig]:
        """The sections of an instance for one person.

        Raises:
            ConfigError: the file is a shared instance's.
        """
        if self.repositories is None:
            raise ConfigError(SHARED_NOT_BUILT)
        return self.repositories

    def shared_instance(self) -> tuple[AppConfig, SharedConfig]:
        """The app and the service of a shared instance.

        Raises:
            ConfigError: the file is one person's.
        """
        if self.app is None or self.shared is None:
            raise ConfigError(f"the configuration has no [{SHARED_KEY}]")
        return self.app, self.shared


def _with_merge_method(section: object, default: object) -> object:
    """The section with `default` as its `merge_method` unless it sets one."""
    if not isinstance(section, dict):
        return section
    table = cast(dict[str, object], section)
    if MERGE_METHOD_KEY in table:
        return table
    return {**table, MERGE_METHOD_KEY: default}
