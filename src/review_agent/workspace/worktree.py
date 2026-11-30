"""The worktree a round works in, and the git calls made on it."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from review_agent.process import CommandResult, CommandRunner
from review_agent.workspace.change import Change
from review_agent.workspace.clone_snapshot import (
    CloneSnapshot,
    capture_clone_snapshot,
)
from review_agent.workspace.constants import (
    COMMIT_IDENTITY_EMAIL,
    COMMIT_IDENTITY_NAME,
    GIT_LOCAL_TIMEOUT_SECONDS,
)
from review_agent.workspace.file_operations import remove_file
from review_agent.workspace.repository_env import worktree_repository_env
from review_agent.workspace.run_git import run_git

SNAPSHOT_COMMIT_MESSAGE = "review-agent snapshot for the own review"


class Worktree:
    """A detached worktree at `head_sha`; everything runs isolated, in `path`.

    The git methods raise `WorkspaceError` only.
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
    ) -> None:
        """Hold the worktree's paths, the runner and the isolated environment."""
        self.path = path
        self.head_sha = head_sha
        self.clone_path = clone_path
        self.admin_dir = admin_dir
        self._index_path = index_path
        self.env = dict(env)
        self._runner = runner

    def run(
        self, argv: Sequence[str], *, timeout: float, stdin_text: str | None = None
    ) -> CommandResult:
        """Run a command in the worktree with the isolated environment.

        Raises:
            The runner's errors.
        """
        return self._runner.run(
            argv, timeout=timeout, env=self.env, cwd=self.path, stdin_text=stdin_text
        )

    def tree_id(self) -> str:
        """The tree of the worktree's files, built in a new index."""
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
        tree = self.tree_id()
        identity = {
            "GIT_AUTHOR_NAME": COMMIT_IDENTITY_NAME,
            "GIT_AUTHOR_EMAIL": COMMIT_IDENTITY_EMAIL,
            "GIT_COMMITTER_NAME": COMMIT_IDENTITY_NAME,
            "GIT_COMMITTER_EMAIL": COMMIT_IDENTITY_EMAIL,
        }
        arguments = ["commit-tree", tree, "-p", self.head_sha]
        arguments += ["-m", SNAPSHOT_COMMIT_MESSAGE]
        return self._git(arguments, extra_env=identity).strip()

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
