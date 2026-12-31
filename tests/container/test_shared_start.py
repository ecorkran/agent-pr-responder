"""Starting a shared instance as root, with a real worker user (slice 110, D10)."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from agent_pr_responder.errors import IsolationError
from agent_pr_responder.instance import open_instance
from agent_pr_responder.process import OsUser
from agent_pr_responder.worker_user import WORKER_USER_VARIABLE
from tests.container.support import run_for_real
from tests.support.app_keys import write_key
from tests.support.shared_stage import SharedHome, shared_home


@pytest.fixture
def home(
    tmp_path: Path, state_parent: Path, monkeypatch: pytest.MonkeyPatch
) -> SharedHome:
    """A home only root can enter, with the state directory outside it."""
    stage = shared_home(tmp_path, monkeypatch)
    monkeypatch.setenv("XDG_STATE_HOME", str(state_parent))
    stage.runner.as_user = run_for_real
    return stage


def test_a_shared_instance_starts(home: SharedHome, worker_user: OsUser) -> None:
    home.start(worker_user).clear_jobs()


def test_a_key_the_worker_can_read_is_refused(
    home: SharedHome, worker_user: OsUser, state_parent: Path
) -> None:
    key = write_key(state_parent / "app.pem")
    os.chown(key, worker_user.uid, worker_user.gid)
    text = home.config.read_text(encoding="utf-8")
    home.config.write_text(text.replace(str(home.key_file), str(key)), encoding="utf-8")

    with pytest.raises(IsolationError, match=f"{worker_user.name} can read.*app.pem"):
        home.start(worker_user)
    assert home.runner.gh_calls() == [] and home.api.requests == []


def test_root_with_no_worker_user_named_is_refused(
    home: SharedHome, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv(WORKER_USER_VARIABLE)
    with pytest.raises(IsolationError, match=f"root needs {WORKER_USER_VARIABLE}"):
        open_instance(home.runner, home.now)
    assert home.runner.calls == []
