"""The whole configuration file."""

from __future__ import annotations

from typing import cast

from pydantic import BaseModel, ConfigDict, field_validator

from review_agent.config.repository_config import RepositoryConfig

KEY_PARTS = 3


class Config(BaseModel):
    """Every configured repository, keyed by lowercased `host/owner/name`."""

    model_config = ConfigDict(extra="forbid")

    repositories: dict[str, RepositoryConfig]

    @field_validator("repositories", mode="before")
    @classmethod
    def _check_keys(cls, value: object) -> object:
        if not isinstance(value, dict):
            raise ValueError("repositories must be a table")
        lowered: dict[str, object] = {}
        originals: dict[str, str] = {}
        for key, section in cast(dict[object, object], value).items():
            key_text = str(key)
            parts = key_text.split("/")
            if len(parts) != KEY_PARTS or not all(parts):
                raise ValueError(f'repositories."{key_text}" must be "host/owner/name"')
            lower = key_text.lower()
            if lower in lowered:
                raise ValueError(
                    f'repositories."{originals[lower]}" and '
                    f'repositories."{key_text}" name the same repository'
                )
            lowered[lower] = section
            originals[lower] = key_text
        return lowered
