"""Helpers the container tests share."""

from __future__ import annotations

import sys
from pathlib import Path

from agent_pr_responder.process import CommandResult, OsUser, SubprocessCommandRunner
from tests.support.recording_runner import RecordingRunner
from tests.support.replaying_runner import RecordedCall
from tests.support.workspace_setup import LocalWorkspace, local_workspace

UID_FIELD = "Uid:"
STATE_FIELD = "State:"
ZOMBIE_STATE = "Z"
# Starts `sleep` in a session of its own, which the runner's group kill misses.
# `Popen` returns once the child has made its session, so no group kill can
# reach it first (a shell's `setsid ... &` loses that race).
STRAY_PROCESS = (
    "import subprocess; "
    "subprocess.Popen(['sleep', '300'], start_new_session=True, "
    "stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)"
)
LEAVE_A_PROCESS = [sys.executable, "-I", "-c", STRAY_PROCESS]
LEAVE_A_PROCESS_AND_HANG = [
    sys.executable,
    "-I",
    "-c",
    f"{STRAY_PROCESS}; import time; time.sleep(300)",
]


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
    """The ids of the live processes whose real user is `uid`, from `/proc`.

    A zombie is dead and waits for the container's init to reap it, so it is left
    out: the tests ask whether a process can still run.
    """
    found: list[int] = []
    for status in Path("/proc").glob("[0-9]*/status"):
        try:
            lines = status.read_text(encoding="utf-8").splitlines()
        except OSError:
            # The process ended while the list was read: it is not one to count.
            continue
        owner = next(line for line in lines if line.startswith(UID_FIELD))
        state = next(line for line in lines if line.startswith(STATE_FIELD))
        if state.split()[1] == ZOMBIE_STATE:
            continue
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
