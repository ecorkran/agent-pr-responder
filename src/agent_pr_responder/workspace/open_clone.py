"""Let a shared job into its own repository's clone only (slice 110, D10)."""

from __future__ import annotations

import logging
from pathlib import Path

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.workspace.workspace_paths import clones_root

logger = logging.getLogger(__name__)

CLOSED_MODE = 0o700
# The worker's own git reads the clone of its job.
OPENED_MODE = 0o755


def open_only(state_dir: Path, clone: Path | None) -> None:
    """Let other users into `clone`, and into no other repository's clone.

    With None, into none. The jobs of one instance run one at a time.

    Raises:
        WorkspaceError: a mode cannot be changed.
    """
    # `{host}/{owner}/{repository}.git`, and the one being made beside it.
    for found in clones_root(state_dir).glob("*/*/*"):
        if not found.is_dir():
            continue
        mode = OPENED_MODE if found == clone else CLOSED_MODE
        try:
            found.chmod(mode)
        except OSError as error:
            logger.exception("cannot change the mode of %s", found)
            raise WorkspaceError(f"cannot close {found}: {error}") from error
