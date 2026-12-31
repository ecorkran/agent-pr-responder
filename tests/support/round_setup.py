"""A real worktree and a repository section, for round tests."""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.host.credentials import EnvironmentCredentials
from agent_pr_responder.process import CommandRunner, SubprocessCommandRunner
from agent_pr_responder.workspace import Worktree, build_isolated_env
from agent_pr_responder.workspace.admin_dir import read_admin_dir
from agent_pr_responder.workspace.worktree import NO_MODEL_ENV
from tests.support.config_text import repository_config
from tests.support.git_repos import CloneAndWorktree, make_clone_and_worktree
from tests.support.workspace_setup import parent_environment, write_global_config


def real_worktree(
    tmp_path: Path,
    runner: CommandRunner | None = None,
    model_env: Mapping[str, str] = NO_MODEL_ENV,
) -> tuple[Worktree, CloneAndWorktree]:
    """A Worktree over a real bare clone, with the isolated environment."""
    repos = make_clone_and_worktree(tmp_path)
    gh_dir = tmp_path / "isolation-gh"
    gh_dir.mkdir()
    env = build_isolated_env(os.environ, gh_dir, tmp_path / "gitconfig", None)
    worktree = Worktree(
        repos.worktree,
        repos.head,
        repos.clone,
        read_admin_dir(repos.worktree, repos.clone),
        tmp_path / "index",
        SubprocessCommandRunner() if runner is None else runner,
        env,
        credentials=EnvironmentCredentials(
            parent_environment(write_global_config(tmp_path))
        ),
        run_as=None,
        model_env=model_env,
    )
    return worktree, repos


def repository(**keys: object) -> RepositoryConfig:
    """The test section with some keys replaced."""
    return repository_config(["reviewer"]).model_copy(update=keys)
