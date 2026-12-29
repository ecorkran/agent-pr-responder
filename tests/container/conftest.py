"""Tests here need root and a worker user: they run in the image's `test` stage.

Everywhere else the whole directory is skipped, with the reason (design D11).
"""

from __future__ import annotations

import os
import shutil
import tempfile
from collections.abc import Generator
from pathlib import Path

import pytest

from agent_pr_responder.process import OsUser, find_os_user
from agent_pr_responder.worker_user import WORKER_USER_VARIABLE

ROOT_UID = 0
# A directory every user can enter: pytest's `tmp_path` is under a root-only one.
SHARED_PARENT = "/var/tmp"
WORLD_ENTERABLE = 0o755


def _worker_or_none() -> OsUser | None:
    name = os.environ.get(WORKER_USER_VARIABLE)
    return find_os_user(name) if name else None


@pytest.fixture(autouse=True)
def require_root_and_worker_user() -> None:
    """Skip a container test unless this is root with a worker user."""
    if os.geteuid() != ROOT_UID:
        pytest.skip("container tests need root: run them in the image's test stage")
    if _worker_or_none() is None:
        pytest.skip(f"container tests need {WORKER_USER_VARIABLE} to name a user")


@pytest.fixture
def worker_user() -> OsUser:
    """The worker user the environment names."""
    user = _worker_or_none()
    assert user is not None
    return user


@pytest.fixture
def state_parent() -> Generator[Path]:
    """A fresh directory the worker user can enter, removed after the test."""
    directory = Path(tempfile.mkdtemp(dir=SHARED_PARENT))
    # `mkdtemp` makes it 700, which the worker could not enter.
    directory.chmod(WORLD_ENTERABLE)
    try:
        yield directory
    finally:
        shutil.rmtree(directory, ignore_errors=True)
