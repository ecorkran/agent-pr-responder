"""Proof that the run lock is held."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RunLock:
    """The held run lock; only `Workspace.run_lock()` hands one out."""

    path: Path
