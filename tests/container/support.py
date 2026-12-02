"""Helpers the container tests share."""

from __future__ import annotations

from pathlib import Path

from review_agent.process import CommandResult, OsUser, SubprocessCommandRunner
from tests.support.recording_runner import RecordingRunner
from tests.support.replaying_runner import RecordedCall
from tests.support.workspace_setup import LocalWorkspace, local_workspace

UID_FIELD = "Uid:"


def container_workspace(
    directory: Path, user: OsUser, runner: RecordingRunner | None = None
) -> LocalWorkspace:
    """A workspace in `directory` that runs as `user` through real processes."""
    return local_workspace(
        directory,
        SubprocessCommandRunner() if runner is None else runner,
        worker_user=user,
    )


def worker_processes(uid: int) -> list[int]:
    """The ids of the processes whose real user is `uid`, from `/proc`."""
    found: list[int] = []
    for status in Path("/proc").glob("[0-9]*/status"):
        try:
            lines = status.read_text(encoding="utf-8").splitlines()
        except OSError:
            # The process ended while the list was read: it is not one to count.
            continue
        owner = next(line for line in lines if line.startswith(UID_FIELD))
        if int(owner.split()[1]) == uid:
            found.append(int(status.parent.name))
    return found


def run_for_real(call: RecordedCall) -> CommandResult:
    """Run a recorded call as it was asked, switching user."""
    return SubprocessCommandRunner().run(
        call.argv,
        timeout=call.timeout,
        env=call.env,
        cwd=call.cwd,
        stdin_text=call.stdin_text,
        run_as=call.run_as,
    )


def switching_runner() -> RecordingRunner:
    """A recording runner whose `run_as` calls really switch user."""
    return RecordingRunner(as_user=run_for_real)
