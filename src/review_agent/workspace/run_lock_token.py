"""The token `run_lock` yields for the lock it holds."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RunLock:
    """The run lock; a workspace accepts only the one it holds now."""

    path: Path
