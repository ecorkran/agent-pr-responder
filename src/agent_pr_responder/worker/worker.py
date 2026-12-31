"""The contract for one worker call."""

from __future__ import annotations

from typing import Protocol

from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.worker.call_kind import WorkerCallKind
from agent_pr_responder.workspace import Worktree


class Worker(Protocol):
    """Judges the findings in a prompt and, for `fix`, edits the worktree."""

    def call(
        self,
        prompt: str,
        worktree: Worktree,
        config: WorkerConfig,
        kind: WorkerCallKind,
    ) -> str:
        """Return the final message.

        Raises:
            WorkerError: the call failed.
            WorkLimitError: a worker that counts could not count the call, and
                the model was not called. Nothing else is raised.
        """
        ...
