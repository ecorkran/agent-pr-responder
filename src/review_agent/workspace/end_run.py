"""The end of a run, however it ended (design D3 Removal, D8 Per run)."""

from __future__ import annotations

import logging
from collections.abc import Callable, Mapping
from pathlib import Path

from review_agent.errors import WorkspaceError
from review_agent.process import CommandRunner
from review_agent.workspace.clone_snapshot import (
    CloneSnapshot,
    capture_clone_snapshot,
    compare_clone_snapshots,
)
from review_agent.workspace.file_operations import remove_file, remove_tree
from review_agent.workspace.workspace_paths import WorkspacePaths

logger = logging.getLogger(__name__)


def end_run(
    runner: CommandRunner,
    paths: WorkspacePaths,
    env: Mapping[str, str],
    snapshot: CloneSnapshot | None,
    admin_dir: Path | None,
) -> list[WorkspaceError]:
    """Compare, delete the worktree and the index, remove the marker.

    Each step is attempted even when an earlier one failed, and what failed is
    returned. The marker stays only when deleting a changed clone failed. A
    worktree that was never made has no `admin_dir` and no snapshot, and its
    `HEAD` is not read.
    """
    failures: list[WorkspaceError] = []
    clone_deletion_failed = False
    if (
        snapshot is not None
        and admin_dir is not None
        and _clone_changed(runner, paths, env, snapshot, admin_dir)
    ):
        clone_deletion_failed = not _attempt(remove_tree, paths.clone, failures)
    _attempt(remove_tree, paths.worktree, failures)
    _attempt(remove_file, paths.index, failures)
    if not clone_deletion_failed:
        _attempt(remove_file, paths.marker, failures)
    return failures


def _attempt(
    remove: Callable[[Path], None], path: Path, failures: list[WorkspaceError]
) -> bool:
    """Run one end step; add its failure to `failures`; return whether it worked."""
    try:
        remove(path)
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
            runner, paths.clone, admin_dir, paths.worktree, paths.index, env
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
