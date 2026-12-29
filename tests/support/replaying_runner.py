"""A CommandRunner that replays expected calls, for tests."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from agent_pr_responder.errors import (
    CommandDirectoryError,
    CommandOutputError,
    CommandStartError,
    CommandTimedOutError,
)
from agent_pr_responder.process import CommandResult, OsUser

FIXTURES = Path(__file__).resolve().parent.parent / "fixtures" / "github"


def load_fixture(name: str) -> str:
    """Return the text of `tests/fixtures/github/{name}`."""
    return (FIXTURES / name).read_text(encoding="utf-8")


@dataclass(frozen=True)
class ExpectedCall:
    """One expected call: its argv and what it returns or raises."""

    argv: Sequence[str]
    result: CommandResult | None = None
    error: (
        CommandStartError
        | CommandTimedOutError
        | CommandOutputError
        | CommandDirectoryError
        | None
    ) = None


@dataclass(frozen=True)
class RecordedCall:
    """One call the code made."""

    argv: list[str]
    timeout: float
    env: dict[str, str] | None
    cwd: Path | None = None
    stdin_text: str | None = None
    run_as: OsUser | None = None


@dataclass
class ReplayingCommandRunner:
    """Returns each expected call's result in order; fails on anything else."""

    expected: list[ExpectedCall] = field(default_factory=list[ExpectedCall])
    calls: list[RecordedCall] = field(default_factory=list[RecordedCall])

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
        run_as: OsUser | None = None,
    ) -> CommandResult:
        actual = list(argv)
        self.calls.append(
            RecordedCall(
                actual,
                timeout,
                None if env is None else dict(env),
                cwd,
                stdin_text,
                run_as,
            )
        )
        index = len(self.calls) - 1
        if index >= len(self.expected):
            raise AssertionError(f"unexpected call {index + 1}: {actual}")
        call = self.expected[index]
        if list(call.argv) != actual:
            raise AssertionError(
                f"call {index + 1} argv mismatch\n"
                f"expected: {list(call.argv)}\nactual:   {actual}"
            )
        if call.error is not None:
            raise call.error
        assert call.result is not None, "expected call has neither result nor error"
        return call.result

    def assert_all_called(self) -> None:
        assert len(self.calls) == len(self.expected), (
            f"{len(self.expected) - len(self.calls)} expected calls not made"
        )


def failing_runner() -> ReplayingCommandRunner:
    """Return a runner that fails the test on any call."""
    return ReplayingCommandRunner()
