"""Remove what killed jobs of a shared instance left (slice 110 design, D10)."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from agent_pr_responder.process import CommandRunner, OsUser
from agent_pr_responder.worker_user.end_processes import end_worker_processes
from agent_pr_responder.worker_user.remove_open_files import remove_open_files
from agent_pr_responder.workspace.file_operations import make_directory, remove_tree
from agent_pr_responder.workspace.open_clone import open_only
from agent_pr_responder.workspace.workspace_paths import jobs_dir


def clear_jobs(
    runner: CommandRunner, state_dir: Path, user: OsUser | None, env: Mapping[str, str]
) -> None:
    """End the worker's processes, then remove its files and close the clones.

    The caller holds the run lock, so no job is running. A job's own directory
    is also removed when its pull request has the next one, which can be never.

    Raises:
        WorkspaceError: the processes were not ended, or a directory stayed.
    """
    if user is not None:
        end_worker_processes(runner, user, env)
        remove_open_files(runner, user, env)
    jobs = jobs_dir(state_dir)
    remove_tree(jobs)
    open_only(state_dir, None)
    make_directory(jobs)
