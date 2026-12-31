"""The watcher's startup, loop and stopping (slice 103 design, D5)."""

from __future__ import annotations

import logging
import signal
from collections.abc import Callable
from pathlib import Path

from agent_pr_responder.config import (
    REPOSITORIES_KEY,
    Config,
    load_config,
    require_watch,
)
from agent_pr_responder.errors import ConfigError
from agent_pr_responder.watch.poll_result import PollResult
from agent_pr_responder.watch.watcher import Watcher

logger = logging.getLogger(__name__)


def watch(
    watcher: Watcher,
    config_path: Path,
    sleep: Callable[[float], None],
    *,
    once: bool,
) -> PollResult:
    """Poll, sleep and poll again; with `once`, return the first poll's result.

    The sleep starts when a poll ends, so polls never overlap. Without `once`
    this does not return: the process is stopped from outside.

    Raises:
        ConfigError: at startup, before any host call, for a file that does not
            load, has no `watch` table or names no repository.
    """
    config, interval = _load_at_startup(config_path)
    watcher.announce(config)
    while True:
        result = watcher.poll()
        if once:
            return result
        if result.poll_seconds is None:
            logger.error(
                "the configuration gave no interval; polling again in %d seconds",
                interval,
            )
        else:
            interval = result.poll_seconds
        sleep(interval)


def install_sigterm_handler() -> None:
    """Make `SIGTERM` stop the process as Ctrl-C does: raise `KeyboardInterrupt`."""
    signal.signal(signal.SIGTERM, signal.default_int_handler)


def _load_at_startup(config_path: Path) -> tuple[Config, int]:
    """The configuration the watcher starts with, and its interval."""
    config = load_config(config_path)
    poll_seconds = require_watch(config, config_path).poll_seconds
    if not config.personal_repositories():
        raise ConfigError(
            f"configuration {config_path} names no repository under {REPOSITORIES_KEY}"
        )
    return config, poll_seconds
