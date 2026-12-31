"""Where one pull request's clone, marker and worktree live."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from agent_pr_responder.target import PullRequestRef

CLONE_SUFFIX = ".git"
TEMPORARY_CLONE_SUFFIX = ".git.tmp"
MARKER_SUFFIX = ".in-use"


def lock_path(state_dir: Path) -> Path:
    """The run lock's file, one for the whole state directory."""
    return state_dir / "lock"


def jobs_dir(state_dir: Path) -> Path:
    """The directory holding every job's own directory (slice 110 design, D10)."""
    return state_dir / "jobs"


def clones_root(state_dir: Path) -> Path:
    """The directory holding every repository's clone."""
    return state_dir / "clones"


@dataclass(frozen=True)
class JobPaths:
    """What one job has to itself, in a directory made for it and removed after."""

    directory: Path

    @property
    def index(self) -> Path:
        """The git index agent-pr-responder stages into."""
        return self.directory / "index"

    @property
    def gh_config_dir(self) -> Path:
        """The worker's `gh` configuration directory."""
        return self.directory / "gh"

    @property
    def git_config(self) -> Path:
        """The git configuration file of a run with a worker user (design D4)."""
        return self.directory / "gitconfig"

    @property
    def home(self) -> Path:
        """The worker's home in a shared instance: all it can write here (D10)."""
        return self.directory / "home"

    @property
    def temporary(self) -> Path:
        """The temporary directory in that home."""
        return self.home / "tmp"


@dataclass(frozen=True)
class WorkspacePaths:
    """The state directory's paths for one pull request."""

    state_dir: Path
    ref: PullRequestRef

    @property
    def job(self) -> JobPaths:
        """The pull request's job directory."""
        return JobPaths(self._of_pull_request(jobs_dir(self.state_dir)))

    @property
    def clones_dir(self) -> Path:
        """The directory holding this repository's clone."""
        return clones_root(self.state_dir) / self.ref.host / self.ref.owner

    @property
    def clone(self) -> Path:
        """The bare clone."""
        return self.clones_dir / f"{self.ref.repository}{CLONE_SUFFIX}"

    @property
    def temporary_clone(self) -> Path:
        """Where a clone is made before it is renamed into place."""
        return self.clones_dir / f"{self.ref.repository}{TEMPORARY_CLONE_SUFFIX}"

    @property
    def marker(self) -> Path:
        """The marker of a run that has not compared its snapshot yet (D8)."""
        return self.clones_dir / f"{self.ref.repository}{MARKER_SUFFIX}"

    @property
    def worktree(self) -> Path:
        """The pull request's worktree."""
        return self._of_pull_request(self.state_dir / "worktrees")

    def _of_pull_request(self, root: Path) -> Path:
        ref = self.ref
        return root / ref.host / ref.owner / ref.repository / str(ref.number)
