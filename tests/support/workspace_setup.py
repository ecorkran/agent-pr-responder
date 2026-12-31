"""A Workspace over a local origin, for tests."""

from __future__ import annotations

import contextlib
import os
from collections.abc import Generator, Mapping
from dataclasses import dataclass
from pathlib import Path

from agent_pr_responder.host.credentials import HostCredentials
from agent_pr_responder.host.port import (
    PullRequest,
    PullRequestState,
    RepositoryPermission,
)
from agent_pr_responder.process import CommandRunner, OsUser, SubprocessCommandRunner
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.workspace import CommitIdentity, Workspace, Worktree
from agent_pr_responder.workspace.workspace_paths import WorkspacePaths
from agent_pr_responder.workspace.worktree import NO_MODEL_ENV
from tests.support.git_repos import git_env, make_origin

REF = PullRequestRef("github.com", "owner", "name", 1)
OPERATOR_NAME = "Test Operator"
OPERATOR_EMAIL = "operator@example.invalid"
PULL_BRANCH = "branch"


def pull_request(
    head_sha: str, ref: PullRequestRef = REF, head_ref: str = PULL_BRANCH
) -> PullRequest:
    """An open pull request at `head_sha` that a round may start on."""
    return PullRequest(
        ref,
        f"https://{ref.host}/{ref.owner}/{ref.repository}/pull/{ref.number}",
        "Title",
        PullRequestState.OPEN,
        "operator",
        head_ref,
        head_sha,
        False,
        RepositoryPermission.WRITE,
        "PR_node_id",
        "main",
        False,
    )


@dataclass(frozen=True)
class LocalWorkspace:
    """A workspace whose clone URL is a local origin repository."""

    workspace: Workspace
    origin: Path
    head: str
    paths: WorkspacePaths
    env: dict[str, str]
    parent_env: dict[str, str]
    global_config: Path


def local_workspace(
    tmp_path: Path,
    runner: CommandRunner | None = None,
    *,
    identity_set: bool = True,
    worker_user: OsUser | None = None,
    credentials: HostCredentials | None = None,
    commit_identity: CommitIdentity | None = None,
    model_env: Mapping[str, str] = NO_MODEL_ENV,
    home_per_job: bool = False,
) -> LocalWorkspace:
    """Build an origin with `refs/pull/1/head` and a workspace cloning it."""
    env = git_env(tmp_path)
    origin, head = make_origin(tmp_path, env)
    state = tmp_path / "state"
    global_config = write_global_config(tmp_path, identity_set=identity_set)
    parent_env = parent_environment(global_config)
    workspace = Workspace(
        SubprocessCommandRunner() if runner is None else runner,
        state,
        lambda ref: str(origin),
        parent_env,
        worker_user,
        credentials=credentials,
        commit_identity=commit_identity,
        model_env=model_env,
        home_per_job=home_per_job,
    )
    paths = WorkspacePaths(state, REF)
    return LocalWorkspace(
        workspace, origin, head, paths, env, parent_env, global_config
    )


def write_global_config(tmp_path: Path, *, identity_set: bool = True) -> Path:
    """A global git configuration of the test's own, with or without identity."""
    path = tmp_path / "global.gitconfig"
    identity = f"[user]\n\tname = {OPERATOR_NAME}\n\temail = {OPERATOR_EMAIL}\n"
    path.write_text(identity if identity_set else "", encoding="utf-8")
    return path


def parent_environment(global_config: Path) -> dict[str, str]:
    """The process's environment, with git reading only the test's configuration."""
    return {**os.environ, "GIT_CONFIG_GLOBAL": str(global_config)}


def home_env(home: Path) -> dict[str, str]:
    """The smallest environment a `Workspace` can be built with."""
    return {"HOME": str(home)}


@contextlib.contextmanager
def locked_worktree(workspace: Workspace, request: PullRequest) -> Generator[Worktree]:
    """The worktree opened under the run lock, as a round opens it."""
    with (
        workspace.run_lock() as lock,
        workspace.open_worktree(request, lock) as worktree,
    ):
        yield worktree
