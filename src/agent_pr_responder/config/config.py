"""The whole configuration file."""

from __future__ import annotations

from typing import cast

from pydantic import BaseModel, ConfigDict, field_validator, model_validator

from agent_pr_responder.config.repository_config import (
    MERGE_METHOD_KEY,
    MERGE_METHOD_VALUES,
    RepositoryConfig,
)
from agent_pr_responder.config.watch_config import WatchConfig
from agent_pr_responder.host.port import MergeMethod

KEY_PARTS = 3
REPOSITORIES_KEY = "repositories"


class Config(BaseModel):
    """Every configured repository, keyed by lowercased `host/owner/name`.

    Keys are checked and sections validated as written, so errors name the key
    the person wrote; the mapping is lowercased after validation. A top-level
    `merge_method` is copied into each section that does not set its own.
    """

    model_config = ConfigDict(extra="forbid")

    repositories: dict[str, RepositoryConfig]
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
        if not isinstance(value, dict):
            raise ValueError("repositories must be a table")
        table = cast(dict[object, object], value)
        originals: dict[str, str] = {}
        for key in table:
            key_text = str(key)
            parts = key_text.split("/")
            if len(parts) != KEY_PARTS or not all(parts):
                raise ValueError(f'repositories."{key_text}" must be "host/owner/name"')
            lower = key_text.lower()
            if lower in originals:
                raise ValueError(
                    f'repositories."{originals[lower]}" and '
                    f'repositories."{key_text}" name the same repository'
                )
            originals[lower] = key_text
        return table

    @field_validator("repositories")
    @classmethod
    def _lowercase_keys(
        cls, repositories: dict[str, RepositoryConfig]
    ) -> dict[str, RepositoryConfig]:
        return {key.lower(): section for key, section in repositories.items()}


def _with_merge_method(section: object, default: object) -> object:
    """The section with `default` as its `merge_method` unless it sets one."""
    if not isinstance(section, dict):
        return section
    table = cast(dict[str, object], section)
    if MERGE_METHOD_KEY in table:
        return table
    return {**table, MERGE_METHOD_KEY: default}
