"""A home of its own for one job of a shared instance (slice 110 design, D10)."""

from __future__ import annotations

import logging

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import OsUser
from agent_pr_responder.workspace.file_operations import make_directory
from agent_pr_responder.workspace.give_tree import give_tree
from agent_pr_responder.workspace.workspace_paths import JobPaths

logger = logging.getLogger(__name__)

HOME_MODE = 0o700


def make_job_home(job: JobPaths, user: OsUser) -> None:
    """Make the job's empty home, with its temporary directory, and give it away.

    The job's directory around it stays root's. It was removed first, so nothing
    an earlier job wrote is here.

    Raises:
        WorkspaceError: it cannot be made or given to `user`.
    """
    make_directory(job.temporary)
    try:
        job.home.chmod(HOME_MODE)
    except OSError as error:
        logger.exception("cannot close %s to other users", job.home)
        raise WorkspaceError(f"cannot close {job.home}: {error}") from error
    give_tree(job.home, user)
