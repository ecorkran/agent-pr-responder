"""The git configuration file that lets the worker user's git accept a worktree."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from agent_pr_responder.process import CommandRunner
from agent_pr_responder.workspace.constants import GIT_LOCAL_TIMEOUT_SECONDS
from agent_pr_responder.workspace.file_operations import remove_file
from agent_pr_responder.workspace.repository_env import NO_REPOSITORY
from agent_pr_responder.workspace.run_git import run_git

SAFE_DIRECTORY_KEY = "safe.directory"


def write_safe_directory(
    runner: CommandRunner,
    config_file: Path,
    worktree: Path,
    env: Mapping[str, str],
    cwd: Path,
) -> None:
    """Write `config_file` anew, holding `worktree` as its one safe directory.

    git does the quoting, so any path is written as it must be read back. A
    file an earlier run left, naming another worktree, is removed first.

    Raises:
        WorkspaceError: the file cannot be removed or git cannot write it.
    """
    remove_file(config_file)
    run_git(
        runner,
        ["config", "--file", str(config_file), SAFE_DIRECTORY_KEY, str(worktree)],
        cwd=cwd,
        env=env,
        repository_env=NO_REPOSITORY,
        timeout=GIT_LOCAL_TIMEOUT_SECONDS,
    )
