"""The contract for one worker call."""

from __future__ import annotations

from typing import Protocol

from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.workspace import Worktree


class Worker(Protocol):
    """Judges the findings in a prompt and edits the worktree."""

    def call(self, prompt: str, worktree: Worktree, config: WorkerConfig) -> str:
        """Return the final message.

        Raises:
            WorkerError: the call failed; nothing else is raised.
        """
        ...
