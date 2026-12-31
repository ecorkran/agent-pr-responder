"""A repository's own settings file in a shared instance (slice 110 design, D2)."""

from agent_pr_responder.team_settings.parse_team_file import parse_team_file
from agent_pr_responder.team_settings.team_file import (
    SETTINGS_PATH,
    PersonSettings,
    RespondMode,
    TeamFile,
)

__all__ = [
    "SETTINGS_PATH",
    "PersonSettings",
    "RespondMode",
    "TeamFile",
    "parse_team_file",
]
