"""The end of a run, however it ended (design D3 Removal, D8 Per run)."""

from __future__ import annotations

import logging
from collections.abc import Mapping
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
) -> list[WorkspaceError]:
    """Compare, delete the worktree, remove the marker; return what failed.

    Each step is attempted even when an earlier one failed. The marker stays
    only when deleting a changed clone failed.
    """
    failures: list[WorkspaceError] = []
    clone_deletion_failed = False
    if snapshot is not None and _clone_changed(runner, paths, env, snapshot):
        try:
            remove_tree(paths.clone)
        except WorkspaceError as error:
            # Carried: the other end steps still run, and the caller raises it.
            logger.exception("end of run: %s", error)
            failures.append(error)
            clone_deletion_failed = True
    try:
        remove_tree(paths.worktree)
    except WorkspaceError as error:
        # Carried: the other end steps still run, and the caller raises it.
        logger.exception("end of run: %s", error)
        failures.append(error)
    if not clone_deletion_failed:
        try:
            remove_file(paths.marker)
        except WorkspaceError as error:
            # Carried: the other end steps still run, and the caller raises it.
            logger.exception("end of run: %s", error)
            failures.append(error)
    return failures


def _clone_changed(
    runner: CommandRunner,
    paths: WorkspacePaths,
    env: Mapping[str, str],
    snapshot: CloneSnapshot,
) -> bool:
    """Whether the clone differs from the run's snapshot, leaving out HEAD."""
    worktree: Path = paths.worktree
    try:
        after = capture_clone_snapshot(runner, paths.clone, worktree, env)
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
