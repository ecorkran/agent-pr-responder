"""What every command works with, built in one place (slice 110 design)."""

from __future__ import annotations

import os
import tomllib
from datetime import UTC, datetime
from functools import partial
from pathlib import Path

from agent_pr_responder.config import config_path
from agent_pr_responder.config.shared_config import SHARED_KEY
from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.host.app_token import open_without_redirect
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.process import (
    CommandRunner,
    OsUser,
    find_os_user,
    gh_config_directories,
)
from agent_pr_responder.settings_source import ConfigSettingsSource
from agent_pr_responder.shared_instance import SharedInstance
from agent_pr_responder.target import clone_url
from agent_pr_responder.worker_user import resolve_worker_user
from agent_pr_responder.workspace import Workspace, state_dir


def open_instance(runner: CommandRunner) -> Instance | SharedInstance:
    """The instance the configuration file describes.

    One person's is built without anything being checked, so each command fails
    where it did before there was another kind. A shared one is checked as a
    whole (slice 110 design, D10).

    Raises:
        The errors of `resolve_worker_user` and `SharedInstance`, for a shared one.
    """
    if not _is_shared(config_path()):
        return Instance(runner)
    user = _resolve_worker_user()
    now = partial(datetime.now, UTC)
    return SharedInstance(runner, user, now, open_without_redirect)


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
        user = _resolve_worker_user()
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


def _is_shared(path: Path) -> bool:
    """Whether the file at `path` has a `[shared]` table.

    A file that cannot be read counts as one person's and nothing is said here:
    the command reports it where it needs the file.
    """
    try:
        return SHARED_KEY in tomllib.loads(path.read_text(encoding=TEXT_ENCODING))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
        return False


def _resolve_worker_user() -> OsUser | None:
    return resolve_worker_user(os.environ, os.geteuid(), find_os_user)
