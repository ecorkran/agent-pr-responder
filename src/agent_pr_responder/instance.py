"""What every command works with, built in one place (slice 110 design)."""

from __future__ import annotations

import os

from agent_pr_responder.config import config_path
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.process import (
    CommandRunner,
    find_os_user,
    gh_config_directories,
)
from agent_pr_responder.settings_source import ConfigSettingsSource
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.worker_user import resolve_worker_user
from agent_pr_responder.workspace import Workspace, state_dir


class Instance:
    """An instance for one person, signed in as they are.

    Building one reads no file and starts no command, so a command fails where
    it first needs what is missing.
    """

    def __init__(self, runner: CommandRunner) -> None:
        """Run every command of the instance through `runner`."""
        self._runner = runner
        self.config_path = config_path()
        self.host = GitHubHost(runner, PAGE_SIZE)
        self.settings = ConfigSettingsSource(self.config_path)

    def plain_workspace(self) -> Workspace:
        """The workspace of a command that runs nothing in a worktree.

        It has no worker user.

        Raises:
            WorkspaceError: `HOME` is not set.
        """
        return Workspace(
            self._runner, state_dir(os.environ), clone_url, os.environ, None
        )

    def round_workspace(self) -> Workspace:
        """The workspace rounds are run in (slice 105 design, D3 and D7).

        Resolves the worker user, then proves it cannot reach the sign-ins. Call
        it before the configuration is loaded and before any host call.

        Raises:
            IsolationError: the instance is half set up, or the user reaches a
                sign-in.
            WorkspaceError: `HOME` is not set.
        """
        user = resolve_worker_user(os.environ, os.geteuid(), find_os_user)
        workspace = Workspace(
            self._runner, state_dir(os.environ), clone_url, os.environ, user
        )
        hidden = [
            workspace.home,
            self.config_path,
            *gh_config_directories(os.environ),
        ]
        workspace.check_isolation(hidden)
        return workspace


def clone_url(ref: PullRequestRef) -> str:
    """The HTTPS URL agent-pr-responder clones a pull request's repository from."""
    return f"https://{ref.host}/{ref.owner}/{ref.repository}.git"
