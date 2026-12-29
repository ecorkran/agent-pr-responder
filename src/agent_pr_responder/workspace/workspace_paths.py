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


def isolated_gh_dir(state_dir: Path) -> Path:
    """The worker's `gh` configuration directory."""
    return state_dir / "isolation" / "gh"


def isolated_git_config(state_dir: Path) -> Path:
    """The git configuration file of a run with a worker user (design D4)."""
    return state_dir / "isolation" / "gitconfig"


@dataclass(frozen=True)
class WorkspacePaths:
    """The state directory's paths for one pull request."""

    state_dir: Path
    ref: PullRequestRef

    @property
    def index(self) -> Path:
        """The git index agent-pr-responder stages into."""
        return self.state_dir / "index"

    @property
    def gh_config_dir(self) -> Path:
        """The worker's `gh` configuration directory."""
        return isolated_gh_dir(self.state_dir)

    @property
    def clones_dir(self) -> Path:
        """The directory holding this repository's clone."""
        return self.state_dir / "clones" / self.ref.host / self.ref.owner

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
        ref = self.ref
        return (
            self.state_dir
            / "worktrees"
            / ref.host
            / ref.owner
            / ref.repository
            / str(ref.number)
        )
