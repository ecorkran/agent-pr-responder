"""Where review-agent keeps its clones, worktrees and lock."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from review_agent.workspace.constants import STATE_DIRECTORY_NAME

XDG_STATE_HOME = "XDG_STATE_HOME"


def state_dir(parent_env: Mapping[str, str]) -> Path:
    """Return the state directory for the parent's environment.

    `$XDG_STATE_HOME/review-agent` when that variable is an absolute path,
    otherwise `~/.local/state/review-agent`.
    """
    configured = parent_env.get(XDG_STATE_HOME)
    if configured and Path(configured).is_absolute():
        return Path(configured) / STATE_DIRECTORY_NAME
    return Path.home() / ".local" / "state" / STATE_DIRECTORY_NAME
