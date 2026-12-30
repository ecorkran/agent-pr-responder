"""The end of a run, however it ended (design D3 Removal, D8 Per run)."""

from __future__ import annotations

import logging
from collections.abc import Callable, Mapping
from functools import partial
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import CommandRunner, OsUser
from agent_pr_responder.worker_user.end_processes import end_worker_processes
from agent_pr_responder.workspace.clone_snapshot import (
    CloneSnapshot,
    capture_clone_snapshot,
    compare_clone_snapshots,
)
from agent_pr_responder.workspace.file_operations import remove_file, remove_tree
from agent_pr_responder.workspace.workspace_paths import WorkspacePaths

logger = logging.getLogger(__name__)


def end_run(
    runner: CommandRunner,
    paths: WorkspacePaths,
    env: Mapping[str, str],
    snapshot: CloneSnapshot | None,
    admin_dir: Path | None,
    worker_user: OsUser | None,
) -> list[WorkspaceError]:
    """End the worker's processes, compare, then delete what the run made.

    Each step is attempted even when an earlier one failed, and what failed is
    returned. The marker stays when deleting a changed clone failed, and when
    the worker user's processes could not be ended: a worker that may still run
    makes the comparison no proof, so the next run remakes the clone. A
    worktree that was never made has no `admin_dir` and no snapshot, and its
    `HEAD` is not read.
    """
    failures: list[WorkspaceError] = []
    keep_marker = False
    if worker_user is not None:
        # First: nothing of the worker may write while the rest is read or removed.
        ended = _attempt(
            partial(end_worker_processes, runner, worker_user, env), failures
        )
        keep_marker = not ended
    if (
        snapshot is not None
        and admin_dir is not None
        and _clone_changed(runner, paths, env, snapshot, admin_dir)
    ):
        removed = _attempt(partial(remove_tree, paths.clone), failures)
        keep_marker = keep_marker or not removed
    _attempt(partial(remove_tree, paths.worktree), failures)
    _attempt(partial(remove_tree, paths.job.directory), failures)
    if not keep_marker:
        _attempt(partial(remove_file, paths.marker), failures)
    return failures


def _attempt(step: Callable[[], None], failures: list[WorkspaceError]) -> bool:
    """Run one end step; add its failure to `failures`; return whether it worked."""
    try:
        step()
    except WorkspaceError as error:
        # Carried: the other end steps still run, and the caller raises it.
        logger.exception("end of run: %s", error)
        failures.append(error)
        return False
    return True


def _clone_changed(
    runner: CommandRunner,
    paths: WorkspacePaths,
    env: Mapping[str, str],
    snapshot: CloneSnapshot,
    admin_dir: Path,
) -> bool:
    """Whether the clone differs from the run's snapshot, leaving out HEAD."""
    try:
        after = capture_clone_snapshot(
            runner, paths.clone, admin_dir, paths.worktree, paths.job.index, env
        )
    except WorkspaceError:
        # An unreadable clone is treated as changed: it is deleted, not raised.
        logger.exception("cannot read the snapshot of %s; deleting it", paths.clone)
        return True
    changed = compare_clone_snapshots(snapshot, after, include_head=False)
    if changed:
        logger.error(
            "the clone %s changed during the run (%s); deleting it",
            paths.clone,
            ", ".join(changed),
        )
    return bool(changed)
