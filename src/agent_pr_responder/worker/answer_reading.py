"""What reading the worker's final message gave."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.worker.worker_answer import WorkerAnswer


@dataclass(frozen=True)
class AnswerReading:
    """The answer found, or none, and every reason it is not valid."""

    answer: WorkerAnswer | None
    reasons: tuple[str, ...]

    @property
    def valid(self) -> bool:
        """An answer was found and nothing is wrong with it."""
        return self.answer is not None and not self.reasons
