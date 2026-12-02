"""The workspace: the lock, the bare clone and one worktree per run (D3, D8)."""

from __future__ import annotations

import contextlib
import logging
from collections.abc import Callable, Generator, Mapping
from pathlib import Path

from review_agent.errors import WorkspaceError
from review_agent.host.port import PullRequest
from review_agent.process import CommandRunner
from review_agent.target import PullRequestRef
from review_agent.workspace.admin_dir import read_admin_dir
from review_agent.workspace.build_isolated_env import build_isolated_env
from review_agent.workspace.clone_snapshot import CloneSnapshot
from review_agent.workspace.commit_identity import CommitIdentity
from review_agent.workspace.constants import GIT_LOCAL_TIMEOUT_SECONDS
from review_agent.workspace.end_run import end_run
from review_agent.workspace.file_operations import (
    exists,
    make_directory,
    remove_file,
    remove_tree,
    write_file,
)
from review_agent.workspace.git_version import check_git_version
from review_agent.workspace.read_commit_identity import read_commit_identity
from review_agent.workspace.refresh_clone import refresh_clone
from review_agent.workspace.repository_env import clone_repository_env
from review_agent.workspace.run_git import run_git, run_git_result
from review_agent.workspace.run_lock import run_lock
from review_agent.workspace.run_lock_token import RunLock
from review_agent.workspace.workspace_paths import WorkspacePaths, isolated_git_config
from review_agent.workspace.worktree import Worktree

logger = logging.getLogger(__name__)

HOME = "HOME"


class Workspace:
    """The one holder of the runner and of the parent's environment."""

    def __init__(
        self,
        runner: CommandRunner,
        state_dir: Path,
        clone_url_for: Callable[[PullRequestRef], str],
        parent_env: Mapping[str, str],
    ) -> None:
        """Hold what every run needs; nothing is touched until a run opens.

        Raises:
            WorkspaceError: `HOME` is not set in the parent's environment.
        """
        home = parent_env.get(HOME)
        if not home:
            raise WorkspaceError(f"{HOME} is not set; set it to your home directory")
        self._home = Path(home)
        self._runner = runner
        self._state_dir = state_dir
        self._clone_url_for = clone_url_for
        self._parent_env = dict(parent_env)
        self._held_lock: RunLock | None = None

    @property
    def state_dir(self) -> Path:
        """The directory that holds the lock, the clones and the worktrees."""
        return self._state_dir

    @property
    def home(self) -> Path:
        """The operator's home directory, from the parent's environment."""
        return self._home

    @contextlib.contextmanager
    def run_lock(self) -> Generator[RunLock]:
        """Hold the run lock for the block, making the state directory first.

        Raises:
            WorkspaceError: the lock cannot be taken, or a run is in progress.
        """
        with run_lock(self._state_dir) as lock:
            self._held_lock = lock
            try:
                yield lock
            finally:
                self._held_lock = None

    def read_commit_identity(self) -> CommitIdentity:
        """The operator's identity, read in the state directory (`run_lock`).

        Raises:
            WorkspaceError: a value is not set, or git cannot read it.
        """
        return read_commit_identity(self._runner, self._state_dir, self._parent_env)

    @contextlib.contextmanager
    def open_worktree(
        self, pull_request: PullRequest, lock: RunLock
    ) -> Generator[Worktree]:
        """Refresh the clone, add the worktree; remove it however it ends.

        `lock` must be the one this workspace's `run_lock()` holds now: a
        marker makes this delete a clone, which is safe only under it.

        Raises:
            WorkspaceError: `lock` is not the held one, or any step failed.
        """
        if lock is not self._held_lock:
            raise WorkspaceError(
                f"the run lock {lock.path} is not the one this workspace holds: "
                "open the worktree inside Workspace.run_lock()"
            )
        paths = WorkspacePaths(self._state_dir, pull_request.ref)
        remove_tree(paths.gh_config_dir)
        make_directory(paths.gh_config_dir)
        env = build_isolated_env(
            self._parent_env,
            paths.gh_config_dir,
            isolated_git_config(self._state_dir),
            None,
        )
        check_git_version(self._runner, self._state_dir, env)
        self._start_marker(paths, env)
        worktree: Worktree | None = None
        snapshot: CloneSnapshot | None = None
        try:
            worktree = self._prepare(paths, env, pull_request)
            snapshot = worktree.clone_snapshot()
            yield worktree
        except BaseException:
            # The block's error is the one raised; end failures are logged.
            self._end(paths, env, snapshot, worktree)
            raise
        failures = self._end(paths, env, snapshot, worktree)
        if failures:
            raise failures[0]

    def _end(
        self,
        paths: WorkspacePaths,
        env: Mapping[str, str],
        snapshot: CloneSnapshot | None,
        worktree: Worktree | None,
    ) -> list[WorkspaceError]:
        admin_dir = None if worktree is None else worktree.admin_dir
        return end_run(self._runner, paths, env, snapshot, admin_dir)

    def _start_marker(self, paths: WorkspacePaths, env: Mapping[str, str]) -> None:
        """A marker left by a killed run remakes the clone; then mark this run."""
        if exists(paths.marker):
            logger.error("%s was left by a run that did not end", paths.marker)
            remove_tree(paths.clone)
            remove_file(paths.marker)
        make_directory(paths.clones_dir)
        write_file(paths.marker, "")

    def _prepare(
        self,
        paths: WorkspacePaths,
        env: Mapping[str, str],
        pull_request: PullRequest,
    ) -> Worktree:
        """Refresh the clone and add a detached worktree at the head."""
        refresh_clone(
            self._runner,
            paths,
            self._clone_url_for(pull_request.ref),
            self._parent_env,
            env,
            pull_request.head_sha,
        )
        self._clone_git(paths.clone, env, ["worktree", "prune"])
        if exists(paths.worktree):
            # A leftover may not be registered, so the exit code is not read.
            run_git_result(
                self._runner,
                ["worktree", "remove", "--force", str(paths.worktree)],
                cwd=paths.clone,
                env=env,
                repository_env=clone_repository_env(paths.clone),
                timeout=GIT_LOCAL_TIMEOUT_SECONDS,
            )
            remove_tree(paths.worktree)
        make_directory(paths.worktree.parent)
        self._clone_git(
            paths.clone,
            env,
            ["worktree", "add", "--detach", str(paths.worktree), pull_request.head_sha],
        )
        return Worktree(
            paths.worktree,
            pull_request.head_sha,
            paths.clone,
            # Read before anything else runs in the new worktree (D4).
            read_admin_dir(paths.worktree, paths.clone),
            paths.index,
            self._runner,
            env,
            parent_env=self._parent_env,
        )

    def _clone_git(
        self, clone: Path, env: Mapping[str, str], arguments: list[str]
    ) -> str:
        return run_git(
            self._runner,
            arguments,
            cwd=clone,
            env=env,
            repository_env=clone_repository_env(clone),
            timeout=GIT_LOCAL_TIMEOUT_SECONDS,
        )
