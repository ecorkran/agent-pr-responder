"""Real git repositories under tmp_path, for workspace tests."""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from pathlib import Path

from agent_pr_responder.workspace import build_isolated_env

IDENTITY = {
    "GIT_AUTHOR_NAME": "test",
    "GIT_AUTHOR_EMAIL": "test@localhost",
    "GIT_COMMITTER_NAME": "test",
    "GIT_COMMITTER_EMAIL": "test@localhost",
}


def git_env(tmp_path: Path) -> dict[str, str]:
    """The isolated environment plus an identity, for setting repositories up."""
    gh_dir = tmp_path / "gh-config"
    gh_dir.mkdir(exist_ok=True)
    return {
        **build_isolated_env(os.environ, gh_dir, tmp_path / "gitconfig", None),
        **IDENTITY,
    }


def git(cwd: Path, *arguments: str, env: dict[str, str] | None = None) -> str:
    """Run git in `cwd` and return its stdout; fail the test on an error."""
    completed = subprocess.run(
        ["git", *arguments],
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout


def commit_file(repository: Path, name: str, text: str, env: dict[str, str]) -> str:
    """Write a file, commit it, and return the commit id."""
    (repository / name).write_text(text, encoding="utf-8")
    git(repository, "add", name, env=env)
    git(repository, "commit", "-q", "-m", f"change {name}", env=env)
    return git(repository, "rev-parse", "HEAD", env=env).strip()


def make_origin(
    tmp_path: Path, env: dict[str, str], number: int = 1
) -> tuple[Path, str]:
    """A repository with one commit, also published as `refs/pull/{number}/head`."""
    origin = tmp_path / "origin"
    origin.mkdir()
    git(origin, "init", "-q", "-b", "main", env=env)
    head = commit_file(origin, "file.txt", "one\n", env)
    git(origin, "update-ref", f"refs/pull/{number}/head", head, env=env)
    return origin, head


@dataclass(frozen=True)
class CloneAndWorktree:
    """A bare clone and a detached worktree at the origin's head."""

    clone: Path
    worktree: Path
    head: str
    env: dict[str, str]


def make_clone_and_worktree(tmp_path: Path) -> CloneAndWorktree:
    """Clone the origin bare and add a detached worktree at its head."""
    env = git_env(tmp_path)
    origin, head = make_origin(tmp_path, env)
    clone = tmp_path / "clone.git"
    git(tmp_path, "clone", "-q", "--bare", str(origin), str(clone), env=env)
    worktree = tmp_path / "worktree"
    git(clone, "worktree", "add", "-q", "--detach", str(worktree), head, env=env)
    return CloneAndWorktree(clone, worktree, head, env)
