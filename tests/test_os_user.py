"""OsUser, find_os_user, popen_user_arguments and the tests' runners' run_as."""

from __future__ import annotations

import os
import pwd
from pathlib import Path

import pytest

from agent_pr_responder.process import (
    CommandResult,
    OsUser,
    find_os_user,
    popen_user_arguments,
)
from tests.support.recording_runner import RecordingRunner
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner

USER = OsUser(name="worker", uid=10001, gid=10002, home=Path("/home/worker"))
OK = CommandResult(returncode=0, stdout="", stderr="")


def test_find_os_user_reads_the_systems_entry() -> None:
    entry = pwd.getpwuid(os.getuid())
    found = find_os_user(entry.pw_name)
    assert found == OsUser(
        name=entry.pw_name,
        uid=entry.pw_uid,
        gid=entry.pw_gid,
        home=Path(entry.pw_dir),
    )


def test_find_os_user_gives_none_for_a_name_the_system_lacks() -> None:
    assert find_os_user("no-such-user-in-this-system") is None


def test_no_user_gives_no_popen_arguments() -> None:
    assert popen_user_arguments(None) == {}


def test_a_user_gives_its_ids_and_no_supplementary_group() -> None:
    assert popen_user_arguments(USER) == {
        "user": 10001,
        "group": 10002,
        "extra_groups": [],
    }


def test_the_replaying_runner_records_run_as() -> None:
    runner = ReplayingCommandRunner(
        [ExpectedCall(["true"], OK), ExpectedCall(["x"], OK)]
    )
    runner.run(["true"], timeout=1, run_as=USER)
    runner.run(["x"], timeout=1)
    assert [call.run_as for call in runner.calls] == [USER, None]


def test_the_recording_runner_answers_a_run_as_call_through_as_user() -> None:
    answered: list[str] = []

    def as_user(call: object) -> CommandResult:
        answered.append("answered")
        return CommandResult(returncode=7, stdout="", stderr="")

    runner = RecordingRunner(as_user=as_user)
    result = runner.run(["id"], timeout=1, run_as=USER)
    assert result.returncode == 7
    assert answered == ["answered"]
    assert runner.calls[0].run_as == USER


def test_the_recording_runner_refuses_a_run_as_call_without_as_user() -> None:
    runner = RecordingRunner()
    with pytest.raises(AssertionError, match="worker"):
        runner.run(["id"], timeout=1, run_as=USER)


def test_the_recording_runner_runs_a_call_without_run_as() -> None:
    runner = RecordingRunner()
    assert runner.run(["true"], timeout=5).returncode == 0
