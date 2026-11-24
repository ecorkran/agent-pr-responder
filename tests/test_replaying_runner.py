import pytest

from review_agent.errors import CommandStartError
from review_agent.process import CommandResult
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
