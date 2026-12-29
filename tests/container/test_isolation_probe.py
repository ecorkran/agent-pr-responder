"""The real probe, as the worker user, against real modes and owners."""

from __future__ import annotations

import shutil
from collections.abc import Generator
from pathlib import Path

import pytest

from agent_pr_responder.errors import IsolationError
from agent_pr_responder.process import OsUser, SubprocessCommandRunner
from agent_pr_responder.worker_user.check_isolation import check_worker_isolation
from agent_pr_responder.workspace import build_isolated_env
from agent_pr_responder.workspace.workspace_paths import (
    isolated_gh_dir,
    isolated_git_config,
)

ROOT_HOME = Path("/root")
PRIVATE_MODE = 0o700
OPEN_MODE = 0o755


def check(
    worker_user: OsUser, state_parent: Path, hidden: list[Path], shared: list[Path]
) -> None:
    env = build_isolated_env(
        {"PATH": "/usr/bin:/bin"},
        isolated_gh_dir(state_parent),
        isolated_git_config(state_parent),
        worker_user,
    )
    check_worker_isolation(SubprocessCommandRunner(), worker_user, env, hidden, shared)


@pytest.fixture
def file_under_root() -> Generator[Path]:
    path = ROOT_HOME / "probe-test-file"
    path.write_text("a sign-in\n", encoding="utf-8")
    try:
        yield path
    finally:
        path.unlink(missing_ok=True)


@pytest.fixture
def directory_under_root() -> Generator[Path]:
    path = ROOT_HOME / "probe-test-state"
    path.mkdir()
    try:
        yield path
    finally:
        shutil.rmtree(path, ignore_errors=True)


def test_roots_home_and_what_only_root_can_enter_give_no_access(
    worker_user: OsUser, state_parent: Path, file_under_root: Path
) -> None:
    private = state_parent / "private"
    private.mkdir()
    private.chmod(PRIVATE_MODE)
    hidden = [ROOT_HOME, file_under_root, private]
    check(worker_user, state_parent, hidden, [state_parent])


def test_an_open_directory_of_roots_is_refused_as_hidden(
    worker_user: OsUser, state_parent: Path
) -> None:
    open_directory = state_parent / "open"
    open_directory.mkdir()
    open_directory.chmod(OPEN_MODE)
    with pytest.raises(IsolationError, match=str(open_directory)):
        check(worker_user, state_parent, [open_directory], [state_parent])


def test_a_state_directory_under_roots_home_is_refused_as_shared(
    worker_user: OsUser, state_parent: Path, directory_under_root: Path
) -> None:
    with pytest.raises(IsolationError, match=str(directory_under_root)):
        check(worker_user, state_parent, [], [directory_under_root])
