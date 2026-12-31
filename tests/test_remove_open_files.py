"""What the worker user left where everybody may write (slice 110 design, D10).

The child is given directories of the test's own here. It never runs over the
real ones outside the container tests.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

from agent_pr_responder.errors import CommandTimedOutError, WorkspaceError
from agent_pr_responder.process import OsUser
from agent_pr_responder.worker_user.remove_open_files import (
    OPEN_DIRECTORIES,
    main,
    remove_open_files,
)
from tests.support.gh import result
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner

USER = OsUser("worker", 10001, 10001, Path("/home/worker"))
ARGV = [
    sys.executable,
    "-I",
    "-m",
    "agent_pr_responder.worker_user.remove_open_files",
    *OPEN_DIRECTORIES,
]


def test_the_child_removes_files_links_and_sealed_directories(tmp_path: Path) -> None:
    first, second, kept = (tmp_path / name for name in ("a", "b", "kept"))
    for directory in (first, second / "sealed", kept):
        directory.mkdir(parents=True)
    (kept / "file").write_text("stays\n", "utf-8")
    (first / "file").write_text("goes\n", "utf-8")
    (first / "link").symlink_to(kept)
    (second / "sealed" / "file").write_text("goes\n", "utf-8")
    (second / "sealed").chmod(0)

    assert main([str(first), str(tmp_path / "missing"), str(second)]) == 0

    assert list(first.iterdir()) == list(second.iterdir()) == []
    assert (kept / "file").exists()


def test_the_child_leaves_what_another_user_owns(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "file").write_text("stays\n", "utf-8")
    monkeypatch.setattr(os, "geteuid", lambda: 10001)
    assert main([str(tmp_path)]) == 0
    assert (tmp_path / "file").exists()


def test_the_child_refuses_as_root(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "file").write_text("stays\n", "utf-8")
    monkeypatch.setattr(os, "geteuid", lambda: 0)
    assert main([str(tmp_path)]) == 1
    assert (tmp_path / "file").exists()


def test_it_is_run_as_the_worker_user_only() -> None:
    runner = ReplayingCommandRunner([ExpectedCall(ARGV, result(""))])
    remove_open_files(runner, USER, {"PATH": "/bin"})
    (call,) = runner.calls
    assert call.run_as == USER


@pytest.mark.parametrize(
    "call",
    [
        ExpectedCall(ARGV, result("", 1, "cannot remove /tmp/x")),
        ExpectedCall(ARGV, error=CommandTimedOutError("took too long")),
    ],
    ids=["exit", "timeout"],
)
def test_what_stays_stops_the_job(call: ExpectedCall) -> None:
    with pytest.raises(WorkspaceError, match="files of worker"):
        remove_open_files(ReplayingCommandRunner([call]), USER, {})
