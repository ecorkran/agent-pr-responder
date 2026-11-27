"""A Workspace over a local origin, for tests."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from review_agent.host.port import PullRequest, PullRequestState, RepositoryPermission
from review_agent.process import CommandRunner, SubprocessCommandRunner
from review_agent.target import PullRequestRef
from review_agent.workspace import Workspace
from review_agent.workspace.workspace_paths import WorkspacePaths
from tests.support.git_repos import git_env, make_origin

REF = PullRequestRef("github.com", "owner", "name", 1)


def pull_request(head_sha: str, ref: PullRequestRef = REF) -> PullRequest:
    """An open pull request at `head_sha` that a round may start on."""
    return PullRequest(
        ref,
        f"https://{ref.host}/{ref.owner}/{ref.repository}/pull/{ref.number}",
        "Title",
        PullRequestState.OPEN,
        "operator",
        "branch",
        head_sha,
        False,
        RepositoryPermission.WRITE,
    )


@dataclass(frozen=True)
class LocalWorkspace:
    """A workspace whose clone URL is a local origin repository."""

    workspace: Workspace
    origin: Path
    head: str
    paths: WorkspacePaths
    env: dict[str, str]


def local_workspace(
    tmp_path: Path, runner: CommandRunner | None = None
) -> LocalWorkspace:
    """Build an origin with `refs/pull/1/head` and a workspace cloning it."""
    env = git_env(tmp_path)
    origin, head = make_origin(tmp_path, env)
    state = tmp_path / "state"
    workspace = Workspace(
        SubprocessCommandRunner() if runner is None else runner,
        state,
        lambda ref: str(origin),
        dict(os.environ),
    )
    return LocalWorkspace(workspace, origin, head, WorkspacePaths(state, REF), env)
