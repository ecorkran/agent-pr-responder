"""What a whole round needs in a test: a clock, a host, a workspace and a push."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path

from review_agent.errors import CommandTimedOutError
from review_agent.host.port import Operator
from review_agent.process import CommandResult, CommandRunner
from tests.support.git_repos import git
from tests.support.recording_host import RecordingHost
from tests.support.recording_runner import RecordingRunner
from tests.support.workspace_setup import (
    PULL_BRANCH,
    LocalWorkspace,
    local_workspace,
    pull_request,
)

NOW = datetime(2026, 11, 30, 12, 0, tzinfo=UTC)


def fixed_clock() -> datetime:
    """The time every round in a test sees."""
    return NOW


def round_workspace(
    tmp_path: Path,
    runner: CommandRunner | None = None,
    *,
    identity_set: bool = True,
) -> LocalWorkspace:
    """A local workspace whose origin has the pull request's branch at the head."""
    local = local_workspace(tmp_path, runner, identity_set=identity_set)
    git(local.origin, "branch", PULL_BRANCH, local.head, env=local.env)
    return local


def branch_head(local: LocalWorkspace) -> str:
    """The origin's head of the pull request's branch."""
    ref = f"refs/heads/{PULL_BRANCH}"
    return git(local.origin, "rev-parse", ref, env=local.env).strip()


def host_for(local: LocalWorkspace) -> RecordingHost:
    """A host holding the pull request of `local`, with its branch read there."""
    request = pull_request(local.head)
    assert request.author_login is not None
    return RecordingHost(
        Operator(request.ref.host, request.author_login),
        request,
        origin=local.origin,
        git_env=local.env,
    )


class PushThenTimeout(RecordingRunner):
    """Runs `git push` for real, then reports it as timed out."""

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
    ) -> CommandResult:
        result = super().run(
            argv, timeout=timeout, env=env, cwd=cwd, stdin_text=stdin_text
        )
        if "push" in argv:
            raise CommandTimedOutError(f"{' '.join(argv)} took too long")
        return result
