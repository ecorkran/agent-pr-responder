"""Read the text of a repository's settings file (slice 110 design, D2). No I/O."""

from __future__ import annotations

import logging
import tomllib

from pydantic import ValidationError

from agent_pr_responder.config.toml_error import describe_toml_error
from agent_pr_responder.errors import SettingsError
from agent_pr_responder.team_settings.team_file import TeamFile

logger = logging.getLogger(__name__)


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
