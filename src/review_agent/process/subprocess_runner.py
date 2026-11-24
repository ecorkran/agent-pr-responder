"""Run commands with `subprocess`."""

from __future__ import annotations

import contextlib
import logging
import os
import signal
import subprocess
from collections.abc import Mapping, Sequence

from review_agent.encoding import TEXT_ENCODING
from review_agent.errors import (
    CommandOutputError,
    CommandStartError,
    CommandTimedOutError,
)
from review_agent.process.command_result import CommandResult

logger = logging.getLogger(__name__)

REAP_TIMEOUT_SECONDS = 5.0


class SubprocessCommandRunner:
    """A `CommandRunner` that starts each command in its own session."""

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
    ) -> CommandResult:
        """Run `argv` with an empty stdin; see `CommandRunner.run`."""
        program = argv[0]
        try:
            child = subprocess.Popen(
                list(argv),
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                env=None if env is None else dict(env),
                start_new_session=True,
            )
        except OSError as error:
            logger.exception("cannot start %s", program)
            raise CommandStartError(f"cannot start {program}: {error}") from error
        stdout, stderr = _communicate(child, program, timeout)
        return CommandResult(
            returncode=child.returncode,
            stdout=_decode(stdout, program),
            stderr=_decode(stderr, program),
        )


def _communicate(
    child: subprocess.Popen[bytes], program: str, timeout: float
) -> tuple[bytes, bytes]:
    """Wait for the child; on timeout kill its process group and raise."""
    try:
        return child.communicate(timeout=timeout)
    except subprocess.TimeoutExpired as error:
        logger.exception("%s timed out after %s seconds", program, timeout)
        _kill_and_reap(child)
        raise CommandTimedOutError(
            f"{program} timed out after {timeout} seconds and was killed"
        ) from error


def _kill_and_reap(child: subprocess.Popen[bytes]) -> None:
    """Kill the child's process group, then reap the child."""
    # The group can already be empty when the child exits at the timeout.
    with contextlib.suppress(ProcessLookupError):
        os.killpg(child.pid, signal.SIGKILL)
    try:
        child.communicate(timeout=REAP_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        # A process in another session still holds the pipes: stop reading them.
        logger.exception("pipes still open after killing pid %s", child.pid)
        for stream in (child.stdout, child.stderr):
            if stream is not None:
                stream.close()
        child.wait()


def _decode(output: bytes, program: str) -> str:
    """Decode a stream as strict UTF-8."""
    try:
        return output.decode(TEXT_ENCODING, errors="strict")
    except UnicodeDecodeError as error:
        logger.exception("output of %s is not UTF-8", program)
        raise CommandOutputError(f"output of {program} is not UTF-8") from error
