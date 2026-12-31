"""The data of the settings file query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.settings_blob import SettingsBlob


class SettingsFileRepository(BaseModel):
    """`repository { object }`; `object` is null when there is no such file."""

    object: SettingsBlob | None


class SettingsFileData(BaseModel):
    """`data { repository }`; `repository` is null when not found."""

    repository: SettingsFileRepository | None
