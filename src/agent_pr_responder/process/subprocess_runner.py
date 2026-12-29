"""Run commands with `subprocess`."""

from __future__ import annotations

import contextlib
import logging
import os
import signal
import subprocess
import tempfile
import time
from collections.abc import Generator, Mapping, Sequence
from pathlib import Path
from typing import IO, TypedDict

from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.errors import (
    CommandDirectoryError,
    CommandOutputError,
    CommandStartError,
    CommandTimedOutError,
)
from agent_pr_responder.process.command_result import CommandResult
from agent_pr_responder.process.os_user import OsUser

logger = logging.getLogger(__name__)

REAP_TIMEOUT_SECONDS = 5.0
WAIT_SLICE_SECONDS = 0.1


class PopenUserArguments(TypedDict, total=False):
    """The `Popen` arguments that start a child as another user."""

    user: int
    group: int
    extra_groups: list[int]


def popen_user_arguments(user: OsUser | None) -> PopenUserArguments:
    """Return `Popen`'s arguments for starting a child as `user`.

    No user gives none. A user gives its ids and no supplementary group, so
    the child holds none of the caller's groups.
    """
    if user is None:
        return {}
    return {"user": user.uid, "group": user.gid, "extra_groups": []}


class SubprocessCommandRunner:
    """A `CommandRunner` that starts each command as its own process group."""

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
        run_as: OsUser | None = None,
    ) -> CommandResult:
        """Run `argv`; see `CommandRunner.run`."""
        program = argv[0]
        if cwd is not None and not cwd.is_dir():
            raise CommandDirectoryError(
                f"cannot run {program}: {cwd} is not a directory"
            )
        child = _start(argv, env, cwd, stdin_text, run_as)
        try:
            stdout, stderr = _wait(child, program, timeout)
        except BaseException:
            # Timeout, interrupt or any other failure: nothing of the group may stay.
            _kill_and_reap(child)
            raise
        _kill_group(child)
        return CommandResult(
            returncode=child.returncode,
            stdout=_decode(stdout, program),
            stderr=_decode(stderr, program),
        )


def _start(
    argv: Sequence[str],
    env: Mapping[str, str] | None,
    cwd: Path | None,
    stdin_text: str | None,
    run_as: OsUser | None,
) -> subprocess.Popen[bytes]:
    """Start the child as a session and process-group leader."""
    program = argv[0]
    with _stdin_source(stdin_text) as stdin:
        try:
            # start_new_session makes the child its own group leader; adding
            # process_group=0 would fail with EPERM after setsid.
            return subprocess.Popen(
                list(argv),
                stdin=stdin,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                env=None if env is None else dict(env),
                cwd=cwd,
                start_new_session=True,
                **popen_user_arguments(run_as),
            )
        except OSError as error:
            logger.exception("cannot start %s", program)
            raise CommandStartError(f"cannot start {program}: {error}") from error


@contextlib.contextmanager
def _stdin_source(stdin_text: str | None) -> Generator[int | IO[bytes]]:
    """Yield the child's stdin: empty, or an unnamed file holding the text.

    A file, not a pipe: the sliced wait calls `communicate` repeatedly, and a
    pipe would need writing across those calls.
    """
    if stdin_text is None:
        yield subprocess.DEVNULL
        return
    with tempfile.TemporaryFile() as source:
        source.write(stdin_text.encode(TEXT_ENCODING))
        source.seek(0)
        yield source


def _wait(
    child: subprocess.Popen[bytes], program: str, timeout: float
) -> tuple[bytes, bytes]:
    """Collect the output until the child exits; raise at the timeout.

    Polls in slices, because one `communicate` returns only when both pipes
    close, which a background process holding them would delay to the timeout.
    """
    deadline = time.monotonic() + timeout
    while True:
        remaining = deadline - time.monotonic()
        try:
            return child.communicate(timeout=max(min(WAIT_SLICE_SECONDS, remaining), 0))
        except subprocess.TimeoutExpired as error:
            if child.poll() is not None:
                return _collect_after_exit(child, program)
            if time.monotonic() >= deadline:
                logger.exception("%s timed out after %s seconds", program, timeout)
                raise CommandTimedOutError(
                    f"{program} timed out after {timeout} seconds and was killed"
                ) from error


def _collect_after_exit(
    child: subprocess.Popen[bytes], program: str
) -> tuple[bytes, bytes]:
    """The direct child exited: kill its group and read what is left."""
    _kill_group(child)
    try:
        return child.communicate(timeout=REAP_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired as error:
        logger.exception(
            "%s exited but a process outside its group holds its pipes", program
        )
        raise CommandTimedOutError(
            f"{program} exited, but a process it started still holds its output"
        ) from error


def _kill_group(child: subprocess.Popen[bytes]) -> None:
    """Kill the child's process group."""
    # A group whose processes have all ended is expected here: Linux reports
    # it as ESRCH, and macOS as EPERM while the ended members are zombies.
    # Our own group's members cannot otherwise refuse SIGKILL from us.
    with contextlib.suppress(ProcessLookupError, PermissionError):
        os.killpg(child.pid, signal.SIGKILL)


def _kill_and_reap(child: subprocess.Popen[bytes]) -> None:
    """Kill the child's process group, then reap the child within a bound."""
    _kill_group(child)
    try:
        child.communicate(timeout=REAP_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        # A process in another session still holds the pipes: stop reading them.
        logger.exception("pipes still open after killing pid %s", child.pid)
        for stream in (child.stdout, child.stderr):
            if stream is not None:
                stream.close()
    try:
        child.wait(timeout=REAP_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        # The child could not be reaped; returning keeps the caller's error.
        logger.exception("pid %s not reaped after killing it", child.pid)


def _decode(output: bytes, program: str) -> str:
    """Decode a stream as strict UTF-8."""
    try:
        return output.decode(TEXT_ENCODING, errors="strict")
    except UnicodeDecodeError as error:
        logger.exception("output of %s is not UTF-8", program)
        raise CommandOutputError(f"output of {program} is not UTF-8") from error
