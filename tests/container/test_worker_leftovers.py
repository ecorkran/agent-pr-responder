"""What the worker leaves behind: sealed files, stray processes, an interrupt."""

from __future__ import annotations

import logging
import os
from pathlib import Path

import pytest

from agent_pr_responder.errors import CommandTimedOutError
from agent_pr_responder.process import OsUser
from tests.container.support import (
    LEAVE_A_PROCESS,
    LEAVE_A_PROCESS_AND_HANG,
    container_workspace,
    worker_processes,
)
from tests.support.git_repos import git
from tests.support.workspace_setup import locked_worktree, pull_request

COMMAND_TIMEOUT_SECONDS = 30
RESTORE_WARNING = "restoring the owner's permissions"
SEAL = "mkdir -p sealed/inner && echo inside > sealed/inner/x.txt"
SEAL_AND_LOCK = (
    f"{SEAL} && echo data > locked.txt && chmod 000 locked.txt sealed/inner sealed"
)


def test_sealed_directories_and_files_are_staged_and_removed_quietly(
    worker_user: OsUser, state_parent: Path, caplog: pytest.LogCaptureFixture
) -> None:
    local = container_workspace(state_parent, worker_user)
    caplog.set_level(logging.WARNING)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        result = worktree.run(
            ["sh", "-c", SEAL_AND_LOCK], timeout=COMMAND_TIMEOUT_SECONDS
        )
        assert result.returncode == 0, result.stderr
        tree = worktree.tree_id()
    names = git(local.paths.clone, "ls-tree", "-r", "--name-only", tree, env=local.env)
    assert {"locked.txt", "sealed/inner/x.txt"} <= set(names.splitlines())
    blob = git(
        local.paths.clone, "cat-file", "blob", f"{tree}:locked.txt", env=local.env
    )
    assert blob == "data\n"
    assert not local.paths.worktree.exists()
    assert not [
        record for record in caplog.records if RESTORE_WARNING in record.message
    ]


def test_a_process_in_another_session_is_gone_after_the_run(
    worker_user: OsUser, state_parent: Path
) -> None:
    local = container_workspace(state_parent, worker_user)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        worktree.run(LEAVE_A_PROCESS, timeout=COMMAND_TIMEOUT_SECONDS)
        assert worker_processes(worker_user.uid)
    assert worker_processes(worker_user.uid) == []
    assert os.getpid() in worker_processes(os.getuid())


def test_an_interrupt_ends_the_workers_processes_and_is_raised_again(
    worker_user: OsUser, state_parent: Path
) -> None:
    local = container_workspace(state_parent, worker_user)
    interrupt = KeyboardInterrupt()
    with pytest.raises(KeyboardInterrupt) as raised:
        with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
            worktree.run(LEAVE_A_PROCESS, timeout=COMMAND_TIMEOUT_SECONDS)
            assert worker_processes(worker_user.uid)
            raise interrupt
    assert raised.value is interrupt
    assert worker_processes(worker_user.uid) == []
    assert not local.paths.worktree.exists()
    assert not local.paths.marker.exists()


def test_a_command_past_its_timeout_leaves_no_worker_process(
    worker_user: OsUser, state_parent: Path
) -> None:
    local = container_workspace(state_parent, worker_user)
    with pytest.raises(CommandTimedOutError):
        with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
            worktree.run(LEAVE_A_PROCESS_AND_HANG, timeout=1)
    assert worker_processes(worker_user.uid) == []
    assert not local.paths.worktree.exists()
