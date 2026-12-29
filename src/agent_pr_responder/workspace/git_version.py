"""Check that git is new enough for the isolated environment (design D3)."""

from __future__ import annotations

import re
from collections.abc import Mapping
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.workspace.constants import (
    GIT_LOCAL_TIMEOUT_SECONDS,
    MINIMUM_GIT_VERSION,
)
from agent_pr_responder.workspace.repository_env import NO_REPOSITORY
from agent_pr_responder.workspace.run_git import run_git

_VERSION = re.compile(r"git version (\d+)\.(\d+)")


def check_git_version(runner: CommandRunner, cwd: Path, env: Mapping[str, str]) -> None:
    """Raise when `git --version` is older than the minimum or unreadable."""
    output = run_git(
        runner,
        ["--version"],
        cwd=cwd,
        env=env,
        repository_env=NO_REPOSITORY,
        timeout=GIT_LOCAL_TIMEOUT_SECONDS,
    )
    match = _VERSION.search(output)
    minimum = ".".join(str(part) for part in MINIMUM_GIT_VERSION)
    if match is None:
        raise WorkspaceError(f"cannot read the git version from {output.strip()!r}")
    version = (int(match[1]), int(match[2]))
    if version < MINIMUM_GIT_VERSION:
        raise WorkspaceError(
            f"git {match[1]}.{match[2]} is too old; {minimum} or later is needed"
        )
