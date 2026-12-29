"""The container tests' own helpers."""

from __future__ import annotations

import os
import stat
import sys
from pathlib import Path

from agent_pr_responder.process import OsUser
from tests.container.support import (
    container_workspace,
    switching_runner,
    worker_processes,
)


def test_the_state_parent_can_be_entered_by_the_worker(state_parent: Path) -> None:
    assert stat.S_IMODE(state_parent.stat().st_mode) == 0o755


def test_worker_processes_lists_a_process_of_the_user(worker_user: OsUser) -> None:
    assert os.getpid() in worker_processes(os.getuid())
    assert worker_processes(worker_user.uid) == []


def test_the_switching_runner_really_runs_as_the_worker(
    worker_user: OsUser, state_parent: Path
) -> None:
    runner = switching_runner()
    result = runner.run(
        [sys.executable, "-I", "-c", "import os; print(os.getuid())"],
        timeout=30,
        run_as=worker_user,
    )
    assert result.stdout.strip() == str(worker_user.uid)
    assert container_workspace(state_parent, worker_user).workspace is not None
