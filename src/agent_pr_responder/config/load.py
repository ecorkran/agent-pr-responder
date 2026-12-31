"""Load the configuration file and look up a repository's section."""

from __future__ import annotations

import logging
import re
import tomllib
from pathlib import Path

from pydantic import ValidationError

from agent_pr_responder.config.config import Config
from agent_pr_responder.config.repository_config import RepositoryConfig
from agent_pr_responder.config.watch_config import POLL_SECONDS_KEY, WatchConfig
from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.errors import ConfigError, RepositoryNotConfiguredError
from agent_pr_responder.target import PullRequestRef

logger = logging.getLogger(__name__)

_BARE_KEY = re.compile(r"[A-Za-z0-9_-]+")


def load_config(path: Path) -> Config:
    """Read, parse and validate the configuration file at `path`.

    Raises:
        ConfigError: the file cannot be read, is not TOML, or is invalid.
    """
    try:
        raw = path.read_bytes()
    except OSError as error:
        logger.exception("cannot read %s", path)
        raise ConfigError(f"cannot read configuration {path}: {error}") from error
    try:
        data = tomllib.loads(raw.decode(TEXT_ENCODING))
    except (UnicodeDecodeError, tomllib.TOMLDecodeError) as error:
        logger.exception("cannot parse %s", path)
        raise ConfigError(f"configuration {path} is not valid TOML: {error}") from error
    try:
        return Config.model_validate(data)
    except ValidationError as error:
        logger.exception("invalid configuration %s", path)
        raise ConfigError(
            f"configuration {path} is invalid: {_describe(error)}"
        ) from error


def lookup_repository(
    config: Config, ref: PullRequestRef, path: Path
) -> RepositoryConfig:
    """Return the section for the pull request's repository.

    Raises:
        ConfigError: the file is a shared instance's.
        RepositoryNotConfiguredError: the repository has no section.
    """
    section = config.personal_repositories().get(repository_key(ref))
    if section is None:
        raise RepositoryNotConfiguredError(
            f'configuration {path} has no section repositories."{_written_key(ref)}"'
        )
    return section


def repository_key(ref: PullRequestRef) -> str:
    """The key of the pull request's repository, as `Config.repositories` has it."""
    return _written_key(ref).lower()


def require_watch(config: Config, path: Path) -> WatchConfig:
    """Return the `watch` table, which only the watcher needs.

    Raises:
        ConfigError: the file at `path` has no `watch` table.
    """
    if config.watch is None:
        raise ConfigError(
            f"configuration {path} has no {POLL_SECONDS_KEY}; add a [watch] table"
        )
    return config.watch


def _written_key(ref: PullRequestRef) -> str:
    """`host/owner/name` in the letter case the reference has."""
    return f"{ref.host}/{ref.owner}/{ref.repository}"


def _describe(error: ValidationError) -> str:
    """Name each failing key in TOML form with its message.

    What concerns the whole file has no key of its own; its message names one.
    """
    return "; ".join(
        f"{_toml_key(detail['loc'])}: {detail['msg']}"
        if detail["loc"]
        else detail["msg"]
        for detail in error.errors()
    )


def _toml_key(location: tuple[int | str, ...]) -> str:
    """Render a Pydantic location as a dotted TOML key."""
    text = ""
    for part in location:
        if isinstance(part, int):
            text += f"[{part}]"
            continue
        segment = part if _BARE_KEY.fullmatch(part) else f'"{part}"'
        text += f".{segment}" if text else segment
    return text
