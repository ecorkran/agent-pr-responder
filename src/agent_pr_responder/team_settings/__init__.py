"""A repository's own settings file in a shared instance (slice 110 design, D2)."""

from agent_pr_responder.team_settings.parse_team_file import (
    parse_team_file,
    read_team_file,
)
from agent_pr_responder.team_settings.resolve_settings import (
    check_team_file,
    resolve_settings,
)
from agent_pr_responder.team_settings.shared_settings_source import (
    KnownSettings,
    SharedRepositorySettings,
    SharedSettingsSource,
    no_settings_file,
)
from agent_pr_responder.team_settings.team_file import (
    SETTINGS_PATH,
    PersonSettings,
    RespondMode,
    TeamFile,
    team_merge_hint,
)

__all__ = [
    "SETTINGS_PATH",
    "KnownSettings",
    "PersonSettings",
    "RespondMode",
    "SharedRepositorySettings",
    "SharedSettingsSource",
    "TeamFile",
    "check_team_file",
    "no_settings_file",
    "parse_team_file",
    "read_team_file",
    "resolve_settings",
    "team_merge_hint",
]
