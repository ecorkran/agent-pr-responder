"""The workspace: the lock, the bare clone and one worktree per run (D3, D8)."""

from __future__ import annotations

import contextlib
import logging
from collections.abc import Callable, Generator, Mapping, Sequence
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.host.credentials import EnvironmentCredentials, HostCredentials
from agent_pr_responder.host.port import PullRequest
from agent_pr_responder.process import CommandRunner, OsUser
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.worker_user.check_isolation import check_worker_isolation
from agent_pr_responder.worker_user.end_processes import end_worker_processes
from agent_pr_responder.worker_user.remove_open_files import remove_open_files
from agent_pr_responder.workspace.admin_dir import read_admin_dir
from agent_pr_responder.workspace.build_isolated_env import build_isolated_env
from agent_pr_responder.workspace.clear_jobs import clear_jobs
from agent_pr_responder.workspace.clone_snapshot import CloneSnapshot
from agent_pr_responder.workspace.commit_identity import CommitIdentity
from agent_pr_responder.workspace.constants import GIT_LOCAL_TIMEOUT_SECONDS
from agent_pr_responder.workspace.end_run import end_run
from agent_pr_responder.workspace.file_operations import (
    exists,
    make_directory,
    remove_file,
    remove_tree,
    write_file,
)
from agent_pr_responder.workspace.git_version import check_git_version
from agent_pr_responder.workspace.give_tree import give_tree
from agent_pr_responder.workspace.job_home import make_job_home
from agent_pr_responder.workspace.open_clone import open_only
from agent_pr_responder.workspace.read_commit_identity import read_commit_identity
from agent_pr_responder.workspace.refresh_clone import refresh_clone
from agent_pr_responder.workspace.repository_env import clone_repository_env
from agent_pr_responder.workspace.run_git import run_git, run_git_result
from agent_pr_responder.workspace.run_lock import run_lock
from agent_pr_responder.workspace.run_lock_token import RunLock
from agent_pr_responder.workspace.safe_directory import write_safe_directory
from agent_pr_responder.workspace.workspace_paths import (
    JobPaths,
    WorkspacePaths,
    jobs_dir,
)
from agent_pr_responder.workspace.worktree import NO_MODEL_ENV, Worktree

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
        worker_user: OsUser | None,
        *,
        credentials: HostCredentials | None = None,
        commit_identity: CommitIdentity | None = None,
        model_env: Mapping[str, str] = NO_MODEL_ENV,
        home_per_job: bool = False,
    ) -> None:
        """Hold what every run needs; nothing is touched until a run opens.

        `worker_user`, when given, runs what the worktree holds (design D1).

        The rest is what a shared instance has instead of a person's sign-ins
        (slice 110 design, D5 and D10). Without `credentials`, git reaches the
        host with the parent's environment. Without `commit_identity`, it is
        read from git's global configuration. `model_env` is given only to the
        commands that call the model. With `home_per_job`, which needs a worker
        user, that user gets an empty home for each job instead of its own.

        Raises:
            WorkspaceError: `HOME` is not set in the parent's environment.
        """
        if home_per_job and worker_user is None:
            raise ValueError("a home for each job needs a worker user to own it")
        home = parent_env.get(HOME)
        if not home:
            raise WorkspaceError(f"{HOME} is not set; set it to your home directory")
        self._home = Path(home)
        self._runner = runner
        self._state_dir = state_dir
        self._clone_url_for = clone_url_for
        self._parent_env = dict(parent_env)
        self._worker_user = worker_user
        if credentials is None:
            credentials = EnvironmentCredentials(self._parent_env)
        self._credentials = credentials
        self._commit_identity = commit_identity
        self._model_env = dict(model_env)
        self._home_per_job = home_per_job
        self._held_lock: RunLock | None = None

    @property
    def state_dir(self) -> Path:
        """The directory that holds the lock, the clones and the worktrees."""
        return self._state_dir

    @property
    def home(self) -> Path:
        """The operator's home directory, from the parent's environment."""
        return self._home

    def check_isolation(self, hidden: Sequence[Path]) -> None:
        """Prove the worker user cannot reach `hidden` and can use the state dir.

        Without a worker user there is nothing to check. The state directory and
        the jobs directory in it are made first, because the probe must find
        them.

        Raises:
            IsolationError: a path is reached wrongly, or the probe did not answer.
            WorkspaceError: the state directory cannot be made.
        """
        if self._worker_user is None:
            return
        jobs = jobs_dir(self._state_dir)
        make_directory(jobs)
        check_worker_isolation(
            self._runner,
            self._worker_user,
            # No job runs yet: the probe is given names it does not use.
            self._isolated_env(JobPaths(jobs)),
            hidden,
            [self._state_dir, jobs],
        )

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

    def clear_jobs(self) -> None:
        """Remove what killed jobs of any pull request left.

        Raises:
            WorkspaceError: a run is in progress, or something stayed.
        """
        with self.run_lock():
            env = self._isolated_env(JobPaths(jobs_dir(self._state_dir)))
            clear_jobs(self._runner, self._state_dir, self._worker_user, env)

    def read_commit_identity(self) -> CommitIdentity:
        """The identity of the agent's commits: the given one, or the operator's.

        The operator's is read in the state directory (`run_lock`).

        Raises:
            WorkspaceError: a value is not set, or git cannot read it.
        """
        if self._commit_identity is not None:
            return self._commit_identity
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
        env = self._isolated_env(paths.job)
        if self._worker_user is not None:
            # First, before anything is made or removed: a process a killed run
            # left must not write while the next run sets up (design D6).
            end_worker_processes(self._runner, self._worker_user, env)
        check_git_version(self._runner, self._state_dir, env)
        self._start_marker(paths, env)
        worktree: Worktree | None = None
        snapshot: CloneSnapshot | None = None
        try:
            # What a killed run of this pull request left goes first.
            remove_tree(paths.job.directory)
            make_directory(paths.job.gh_config_dir)
            if self._home_per_job and self._worker_user is not None:
                remove_open_files(self._runner, self._worker_user, env)
                make_job_home(paths.job, self._worker_user)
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

    def _isolated_env(self, job: JobPaths) -> dict[str, str]:
        """The environment of everything run in a worktree, for the worker user."""
        return build_isolated_env(
            self._parent_env,
            job.gh_config_dir,
            job.git_config,
            self._worker_user,
            job if self._home_per_job else None,
        )

    def _end(
        self,
        paths: WorkspacePaths,
        env: Mapping[str, str],
        snapshot: CloneSnapshot | None,
        worktree: Worktree | None,
    ) -> list[WorkspaceError]:
        admin_dir = None if worktree is None else worktree.admin_dir
        return end_run(self._runner, paths, env, snapshot, admin_dir, self._worker_user)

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
            self._credentials,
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
        # Read before anything else runs in the new worktree (D4).
        admin_dir = read_admin_dir(paths.worktree, paths.clone)
        if self._worker_user is not None:
            if self._home_per_job:
                open_only(self._state_dir, paths.clone)
            self._hand_over(paths, env, self._worker_user)
        return Worktree(
            paths.worktree,
            pull_request.head_sha,
            paths.clone,
            admin_dir,
            paths.job.index,
            self._runner,
            env,
            credentials=self._credentials,
            run_as=self._worker_user,
            model_env=self._model_env,
        )

    def _hand_over(
        self, paths: WorkspacePaths, env: Mapping[str, str], user: OsUser
    ) -> None:
        """Let the worker user's git accept the worktree, then give it the tree."""
        write_safe_directory(
            self._runner,
            paths.job.git_config,
            paths.worktree,
            env,
            paths.clone,
        )
        give_tree(paths.worktree, user)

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
