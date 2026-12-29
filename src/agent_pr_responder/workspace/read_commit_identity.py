"""Read the operator's commit identity from git's global configuration (D5)."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.workspace.commit_identity import CommitIdentity
from agent_pr_responder.workspace.constants import GIT_LOCAL_TIMEOUT_SECONDS
from agent_pr_responder.workspace.repository_env import NO_REPOSITORY
from agent_pr_responder.workspace.run_git import run_git_result

NAME_KEY = "user.name"
EMAIL_KEY = "user.email"
# `git config --get` exits with this when the key is not set.
KEY_NOT_SET_EXIT_CODE = 1


def read_commit_identity(
    runner: CommandRunner, cwd: Path, parent_env: Mapping[str, str]
) -> CommitIdentity:
    """The operator's name and email from git's global configuration.

    Raises:
        WorkspaceError: a value is not set, or git cannot read the configuration.
    """
    return CommitIdentity(
        name=_read_value(runner, cwd, parent_env, NAME_KEY),
        email=_read_value(runner, cwd, parent_env, EMAIL_KEY),
    )


def _read_value(
    runner: CommandRunner, cwd: Path, parent_env: Mapping[str, str], key: str
) -> str:
    result = run_git_result(
        runner,
        ["config", "--global", "--includes", "--get", key],
        cwd=cwd,
        env=parent_env,
        repository_env=NO_REPOSITORY,
        timeout=GIT_LOCAL_TIMEOUT_SECONDS,
    )
    value = result.stdout.strip()
    # A key set to nothing names nobody, so it counts as not set.
    if result.returncode == KEY_NOT_SET_EXIT_CODE or (
        result.returncode == 0 and not value
    ):
        raise WorkspaceError(
            f"git's global configuration has no {key}, which a pushed commit "
            f"needs: set it with `git config --global {key}`"
        )
    if result.returncode != 0:
        raise WorkspaceError(
            f"git config --global --get {key} exited {result.returncode}: "
            f"{result.stderr.strip()}"
        )
    return value
