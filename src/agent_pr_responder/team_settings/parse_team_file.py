"""Read a repository's settings file (slice 110 design, D2)."""

from __future__ import annotations

import logging
import tomllib
from pathlib import Path

from pydantic import ValidationError

from agent_pr_responder.config.toml_error import describe_toml_error
from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.errors import SettingsError
from agent_pr_responder.team_settings.team_file import TeamFile

logger = logging.getLogger(__name__)


def read_team_file(path: Path) -> TeamFile:
    """The settings in the file at `path`, for a person who checks one.

    Raises:
        SettingsError: it cannot be read, or as `parse_team_file` says.
    """
    try:
        text = path.read_text(encoding=TEXT_ENCODING)
    except (OSError, UnicodeDecodeError) as error:
        logger.exception("cannot read %s", path)
        raise SettingsError(f"cannot read {path}: {error}") from error
    return parse_team_file(text)


def parse_team_file(text: str) -> TeamFile:
    """Return the settings in `text`.

    Raises:
        SettingsError: it is not TOML, or invalid; the message names each key.
    """
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as error:
        logger.exception("cannot parse the settings file")
        raise SettingsError(f"the settings file is not valid TOML: {error}") from error
    try:
        return TeamFile.model_validate(data)
    except ValidationError as error:
        logger.exception("the settings file is invalid")
        raise SettingsError(
            f"the settings file is invalid: {describe_toml_error(error)}"
        ) from error
