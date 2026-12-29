from pathlib import Path

import pytest

from agent_pr_responder.errors import (
    CommandDirectoryError,
    CommandOutputError,
    CommandStartError,
)
from agent_pr_responder.process import CommandResult
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    failing_runner,
)

OK = CommandResult(0, "out", "")


def test_matching_call_returns_result() -> None:
    runner = ReplayingCommandRunner([ExpectedCall(["a", "b"], OK)])
    assert runner.run(["a", "b"], timeout=1, env={"X": "1"}) == OK
    assert runner.calls[0].timeout == 1
    assert runner.calls[0].env == {"X": "1"}
    runner.assert_all_called()


def test_mismatched_argv_fails() -> None:
    runner = ReplayingCommandRunner([ExpectedCall(["a"], OK)])
    with pytest.raises(AssertionError, match="argv mismatch"):
        runner.run(["b"], timeout=1)


def test_extra_call_fails() -> None:
    with pytest.raises(AssertionError, match="unexpected call"):
        failing_runner().run(["a"], timeout=1)


def test_configured_exception_is_raised() -> None:
    error = CommandStartError("cannot start gh")
    runner = ReplayingCommandRunner([ExpectedCall(["gh"], error=error)])
    with pytest.raises(CommandStartError):
        runner.run(["gh"], timeout=1)


def test_assert_all_called_fails_when_calls_missing() -> None:
    runner = ReplayingCommandRunner([ExpectedCall(["a"], OK)])
    with pytest.raises(AssertionError, match="not made"):
        runner.assert_all_called()


def test_cwd_and_stdin_text_are_recorded(tmp_path: Path) -> None:
    runner = ReplayingCommandRunner([ExpectedCall(["a"], OK)])
    runner.run(["a"], timeout=1, cwd=tmp_path, stdin_text="input é")
    assert runner.calls[0].cwd == tmp_path
    assert runner.calls[0].stdin_text == "input é"


def test_cwd_and_stdin_text_default_to_none() -> None:
    runner = ReplayingCommandRunner([ExpectedCall(["a"], OK)])
    runner.run(["a"], timeout=1)
    assert runner.calls[0].cwd is None
    assert runner.calls[0].stdin_text is None


@pytest.mark.parametrize(
    "error",
    [CommandOutputError("not UTF-8"), CommandDirectoryError("not a directory")],
)
def test_output_and_directory_errors_are_raised(
    error: CommandOutputError | CommandDirectoryError,
) -> None:
    runner = ReplayingCommandRunner([ExpectedCall(["a"], error=error)])
    with pytest.raises(type(error)):
        runner.run(["a"], timeout=1)
