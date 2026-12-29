"""Make the bare clone when absent and fetch the pull request's head (D3)."""

from __future__ import annotations

import logging
from collections.abc import Mapping

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.workspace.constants import (
    GIT_LOCAL_TIMEOUT_SECONDS,
    GIT_NETWORK_TIMEOUT_SECONDS,
)
from agent_pr_responder.workspace.file_operations import exists, remove_tree, rename
from agent_pr_responder.workspace.repository_env import (
    NO_REPOSITORY,
    clone_repository_env,
)
from agent_pr_responder.workspace.run_git import run_git
from agent_pr_responder.workspace.workspace_paths import WorkspacePaths

logger = logging.getLogger(__name__)

PULL_REF_PREFIX = "refs/agent-pr-responder/pull"


def refresh_clone(
    runner: CommandRunner,
    paths: WorkspacePaths,
    clone_url: str,
    parent_env: Mapping[str, str],
    isolated_env: Mapping[str, str],
    head_sha: str,
) -> None:
    """Clone when needed, fetch the head, and confirm it is `head_sha`.

    `clone` and `fetch` get the parent's environment.
    """
    if not exists(paths.clone):
        _clone(runner, paths, clone_url, parent_env)
    number = paths.ref.number
    local_ref = f"{PULL_REF_PREFIX}/{number}"
    try:
        run_git(
            runner,
            ["fetch", "origin", f"+refs/pull/{number}/head:{local_ref}"],
            cwd=paths.clone,
            env=parent_env,
            repository_env=clone_repository_env(paths.clone),
            timeout=GIT_NETWORK_TIMEOUT_SECONDS,
        )
    except WorkspaceError as error:
        logger.exception("fetch into %s failed", paths.clone)
        raise WorkspaceError(
            f"cannot fetch pull request {number} into {paths.clone} "
            f"(the clone can be deleted and is made again): {error}"
        ) from error
    fetched = run_git(
        runner,
        ["rev-parse", local_ref],
        cwd=paths.clone,
        env=isolated_env,
        repository_env=clone_repository_env(paths.clone),
        timeout=GIT_LOCAL_TIMEOUT_SECONDS,
    ).strip()
    if fetched != head_sha:
        raise WorkspaceError(
            f"the pull request's head moved from {head_sha} to {fetched} "
            "while it was read; run again"
        )


def _clone(
    runner: CommandRunner,
    paths: WorkspacePaths,
    clone_url: str,
    parent_env: Mapping[str, str],
) -> None:
    """Clone into a temporary directory, then rename it into place."""
    remove_tree(paths.temporary_clone)
    run_git(
        runner,
        ["clone", "--bare", clone_url, str(paths.temporary_clone)],
        cwd=paths.clones_dir,
        env=parent_env,
        repository_env=NO_REPOSITORY,
        timeout=GIT_NETWORK_TIMEOUT_SECONDS,
    )
    rename(paths.temporary_clone, paths.clone)
