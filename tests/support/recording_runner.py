"""A runner that records every call and runs it for real."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from agent_pr_responder.process import CommandResult, OsUser, SubprocessCommandRunner
from tests.support.replaying_runner import RecordedCall


@dataclass
class RecordingRunner:
    """Records each call, runs `before_each` on it, then runs it for real.

    A call with `run_as` is never run here: no test on a plain machine switches
    user. `as_user` answers it, or the call fails the test.
    """

    before_each: Callable[[RecordedCall], None] | None = None
    as_user: Callable[[RecordedCall], CommandResult] | None = None
    calls: list[RecordedCall] = field(default_factory=list[RecordedCall])
    inner: SubprocessCommandRunner = field(default_factory=SubprocessCommandRunner)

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
        call = RecordedCall(
            list(argv),
            timeout,
            None if env is None else dict(env),
            cwd,
            stdin_text,
            run_as,
        )
        self.calls.append(call)
        if self.before_each is not None:
            self.before_each(call)
        if run_as is not None:
            if self.as_user is None:
                raise AssertionError(
                    f"a call as {run_as.name} reached the recording runner "
                    f"with no `as_user`: {list(argv)}"
                )
            return self.as_user(call)
        return self.inner.run(
            argv, timeout=timeout, env=env, cwd=cwd, stdin_text=stdin_text
        )

    def git_calls(self) -> list[RecordedCall]:
        """The calls whose program is git."""
        return [call for call in self.calls if call.argv[0] == "git"]


def git_subcommand(call: RecordedCall) -> str:
    """The git subcommand of a call built by `build_git_args`."""
    arguments = call.argv[1:]
    while arguments and arguments[0] == "-c":
        arguments = arguments[2:]
    return arguments[0]
