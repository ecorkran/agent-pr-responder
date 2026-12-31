"""The watcher's startup, loop and stopping (slice 103 design, D5)."""

from __future__ import annotations

import logging
import signal
from collections.abc import Callable
from typing import Protocol

from agent_pr_responder.watch.poll_result import PollResult

logger = logging.getLogger(__name__)


class Poller(Protocol):
    """Something the loop can drive: one person's watcher, or the shared one."""

    def start(self) -> int:
        """Check the configuration, say what is watched, return the interval.

        Raises:
            ConfigError: before any host call.
        """
        ...

    def poll(self) -> PollResult:
        """Make one pass; nothing is raised for what fails in it."""
        ...


def watch(
    watcher: Poller,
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
    interval = watcher.start()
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
