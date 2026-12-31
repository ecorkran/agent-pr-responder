"""What every command works with, built in one place (slice 110 design)."""

from __future__ import annotations

import os
import tomllib
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

from agent_pr_responder.config import config_path
from agent_pr_responder.config.shared_config import SHARED_KEY
from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.end import EndRun, end_pull_request
from agent_pr_responder.host.app_token import open_without_redirect
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.measure import Measure, collect_measure
from agent_pr_responder.process import (
    CommandRunner,
    OsUser,
    find_os_user,
    gh_config_directories,
)
from agent_pr_responder.review_state import ReviewState, read_review_state
from agent_pr_responder.round import run_round
from agent_pr_responder.settings_source import ConfigSettingsSource
from agent_pr_responder.shared_instance import SharedInstance
from agent_pr_responder.target import clone_url
from agent_pr_responder.watch import Attended, Poller, Watcher, round_attended
from agent_pr_responder.worker import Worker
from agent_pr_responder.worker_user import resolve_worker_user
from agent_pr_responder.workspace import Workspace, state_dir

__all__ = ["Instance", "SharedInstance", "open_instance"]


def open_instance(
    runner: CommandRunner, now: Callable[[], datetime]
) -> Instance | SharedInstance:
    """The instance the configuration file describes.

    One person's is built without anything being checked, so each command fails
    where it did before there was another kind. A shared one is checked as a
    whole (slice 110 design, D10).

    Raises:
        The errors of `resolve_worker_user` and `SharedInstance`, for a shared one.
    """
    if not _is_shared(config_path()):
        return Instance(runner, now)
    return SharedInstance(runner, _resolve_worker_user(), now, open_without_redirect)


class Instance:
    """An instance for one person, signed in as they are.

    Building one reads no file and starts no command, so a command fails where
    it first needs what is missing.
    """

    def __init__(self, runner: CommandRunner, now: Callable[[], datetime]) -> None:
        """Run every command of the instance through `runner`."""
        self._runner = runner
        self._now = now
        self.config_path = config_path()
        self.host = GitHubHost(runner, PAGE_SIZE)
        self.settings = ConfigSettingsSource(self.config_path)

    def read_review_state(self, url: str) -> ReviewState:
        """What `findings` shows."""
        return read_review_state(url, self.settings, self.host)

    def respond(self, url: str, worker: Worker, *, dry_run: bool) -> Attended:
        """Run a round that a person asked for."""
        # First: a half-set-up instance ends here, before any host call.
        workspace = self.round_workspace()
        run = run_round(
            url,
            self.settings,
            self.host,
            workspace,
            worker,
            self._now,
            dry_run=dry_run,
            unattended=False,
        )
        return round_attended(run, dry_run=dry_run)

    def end(self, url: str, *, dry_run: bool) -> EndRun:
        """Apply the end rule that a person asked for."""
        return end_pull_request(
            url,
            self.settings,
            self.host,
            self.plain_workspace(),
            self._now,
            dry_run=dry_run,
        )

    def measure(self) -> Measure:
        """What `report` counts."""
        return collect_measure(self.config_path, self.host)

    def watcher(
        self, worker: Worker, echo: Callable[[str], None], *, dry_run: bool
    ) -> Poller:
        """A watcher of the person's own pull requests."""
        return Watcher(
            self.config_path,
            self.settings,
            self.host,
            self.round_workspace(),
            worker,
            self._now,
            echo,
            dry_run=dry_run,
        )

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
