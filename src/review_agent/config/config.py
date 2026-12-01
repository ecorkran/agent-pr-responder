"""The whole configuration file."""

from __future__ import annotations

from typing import cast

from pydantic import BaseModel, ConfigDict, field_validator

from review_agent.config.repository_config import RepositoryConfig
from review_agent.config.watch_config import WatchConfig

KEY_PARTS = 3
REPOSITORIES_KEY = "repositories"


class Config(BaseModel):
    """Every configured repository, keyed by lowercased `host/owner/name`.

    Keys are checked and sections validated as written, so errors name the key
    the person wrote; the mapping is lowercased after validation.
    """

    model_config = ConfigDict(extra="forbid")

    repositories: dict[str, RepositoryConfig]
    watch: WatchConfig | None = None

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
