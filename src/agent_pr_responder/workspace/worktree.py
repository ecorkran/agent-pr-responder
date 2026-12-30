"""The worktree a round works in, and the git calls made on it."""

from __future__ import annotations

import logging
from collections.abc import Mapping, Sequence
from pathlib import Path
from types import MappingProxyType

from agent_pr_responder.errors import PushFailedError, WorkspaceError
from agent_pr_responder.host.credentials import HostCredentials
from agent_pr_responder.process import CommandResult, CommandRunner, OsUser
from agent_pr_responder.workspace.change import Change
from agent_pr_responder.workspace.clone_snapshot import (
    CloneSnapshot,
    capture_clone_snapshot,
)
from agent_pr_responder.workspace.commit_identity import CommitIdentity
from agent_pr_responder.workspace.constants import (
    COMMIT_IDENTITY_EMAIL,
    COMMIT_IDENTITY_NAME,
    GIT_LOCAL_TIMEOUT_SECONDS,
    GIT_NETWORK_TIMEOUT_SECONDS,
)
from agent_pr_responder.workspace.file_operations import remove_file
from agent_pr_responder.workspace.repository_env import (
    clone_repository_env,
    worktree_repository_env,
)
from agent_pr_responder.workspace.run_git import run_git, run_git_result

# One person's model sign-in is in the worker's home or the isolated environment.
NO_MODEL_ENV: Mapping[str, str] = MappingProxyType({})
SNAPSHOT_COMMIT_MESSAGE = "agent-pr-responder snapshot for the own review"

logger = logging.getLogger(__name__)


class Worktree:
    """A detached worktree at `head_sha`; everything runs isolated, in `path`.

    Only `push` gets the host's credentials. `push` raises `PushFailedError`;
    the other git methods raise `WorkspaceError` only.
    """

    def __init__(
        self,
        path: Path,
        head_sha: str,
        clone_path: Path,
        admin_dir: Path,
        index_path: Path,
        runner: CommandRunner,
        env: Mapping[str, str],
        *,
        credentials: HostCredentials,
        run_as: OsUser | None,
        model_env: Mapping[str, str] = NO_MODEL_ENV,
    ) -> None:
        """Hold the paths, the runner and the isolated environment.

        `credentials` are for `push` only. `model_env`, the variables that carry
        the model's sign-in, is for the commands `run` is asked to give it to.
        Neither is ever merged into `env`.
        """
        self.path = path
        self.head_sha = head_sha
        self.clone_path = clone_path
        self.admin_dir = admin_dir
        self._index_path = index_path
        self.env = dict(env)
        self._credentials = credentials
        self._model_env = dict(model_env)
        self._runner = runner
        self._run_as = run_as

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        stdin_text: str | None = None,
        with_model_env: bool = False,
    ) -> CommandResult:
        """Run a command in the worktree with the isolated environment.

        `with_model_env` adds the model's sign-in, for a command that calls the
        model itself.

        With a worker user the command runs as that user; agent-pr-responder's own git
        calls (`_git`) never do.

        Raises:
            The runner's errors.
        """
        return self._runner.run(
            argv,
            timeout=timeout,
            env={**self.env, **self._model_env} if with_model_env else self.env,
            cwd=self.path,
            stdin_text=stdin_text,
            run_as=self._run_as,
        )

    def tree_id(self) -> str:
        """The tree of the worktree's files, built in a new index."""
        # The run lock is held, so no other git uses this index: a lock file
        # here was left by a killed git and would fail every later run.
        remove_file(self._index_path.with_name(f"{self._index_path.name}.lock"))
        remove_file(self._index_path)
        # Reading the head first keeps a tracked file that `.gitignore` matches.
        self._git(["read-tree", self.head_sha])
        self._git(["add", "--all"])
        return self._git(["write-tree"]).strip()

    def changed(self) -> bool:
        """Whether the worktree's tree differs from the head's."""
        head_tree = self._git(["rev-parse", f"{self.head_sha}^{{tree}}"]).strip()
        return self.tree_id() != head_tree

    def changed_paths(self, old_tree: str, new_tree: str) -> list[str]:
        """The paths that differ between two trees."""
        output = self._git(["diff", "--name-only", old_tree, new_tree])
        return output.splitlines()

    def read_change(self, tree: str) -> Change:
        """The change from the head to `tree`, a tree `tree_id()` returned."""
        stat = self._git(["diff", "--stat", self.head_sha, tree])
        diff = self._git(["diff", self.head_sha, tree])
        return Change(stat=stat, diff=diff, tree=tree)

    def snapshot_commit(self) -> str:
        """Commit the worktree's tree on the head, creating no ref; return its id."""
        identity = CommitIdentity(COMMIT_IDENTITY_NAME, COMMIT_IDENTITY_EMAIL)
        return self.commit_change(self.tree_id(), SNAPSHOT_COMMIT_MESSAGE, identity)

    def commit_change(self, tree: str, message: str, identity: CommitIdentity) -> str:
        """Commit `tree` on the head, moving no ref; return the commit id."""
        identity_env = {
            "GIT_AUTHOR_NAME": identity.name,
            "GIT_AUTHOR_EMAIL": identity.email,
            "GIT_COMMITTER_NAME": identity.name,
            "GIT_COMMITTER_EMAIL": identity.email,
        }
        arguments = ["commit-tree", tree, "-p", self.head_sha, "-m", message]
        return self._git(arguments, extra_env=identity_env).strip()

    def push(self, commit: str, branch: str) -> None:
        """Push `commit` to the origin's `branch`, never by force.

        Raises:
            PushFailedError: git rejected the push or could not be run.
        """
        refspec = f"{commit}:refs/heads/{branch}"
        try:
            result = run_git_result(
                self._runner,
                ["push", "origin", refspec],
                cwd=self.clone_path,
                env=self._credentials.environment(),
                repository_env=clone_repository_env(self.clone_path),
                timeout=GIT_NETWORK_TIMEOUT_SECONDS,
            )
        except WorkspaceError as error:
            logger.exception("push of %s to %s failed", commit, branch)
            raise PushFailedError(str(error)) from error
        if result.returncode != 0:
            raise PushFailedError(
                f"git push of {commit} to {branch} exited {result.returncode}: "
                f"{result.stderr.strip()}"
            )

    def clone_snapshot(self) -> CloneSnapshot:
        """Capture the clone's snapshot (design D8)."""
        return capture_clone_snapshot(
            self._runner,
            self.clone_path,
            self.admin_dir,
            self.path,
            self._index_path,
            self.env,
        )

    def _git(
        self, arguments: list[str], extra_env: Mapping[str, str] | None = None
    ) -> str:
        env = self.env if extra_env is None else {**self.env, **extra_env}
        return run_git(
            self._runner,
            arguments,
            cwd=self.path,
            env=env,
            repository_env=worktree_repository_env(
                self.admin_dir, self.clone_path, self.path, self._index_path
            ),
            timeout=GIT_LOCAL_TIMEOUT_SECONDS,
        )
