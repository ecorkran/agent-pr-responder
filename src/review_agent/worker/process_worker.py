"""The worker as a child process in the worktree (design D7, Parent)."""

from __future__ import annotations

import logging
import sys

from pydantic import ValidationError

from review_agent.config import WorkerConfig
from review_agent.errors import WorkerError
from review_agent.process import RUNNER_ERRORS
from review_agent.worker.worker_request import WorkerRequest
from review_agent.worker.worker_response import WorkerResponse
from review_agent.workspace import Worktree

logger = logging.getLogger(__name__)

CHILD_MODULE = "review_agent.worker.child"
STDERR_TAIL_CHARACTERS = 4000


def child_argv() -> list[str]:
    """The child's command: this interpreter, isolated from the worktree's path."""
    return [sys.executable, "-I", "-m", CHILD_MODULE]


class ProcessWorker:
    """Runs each call as a new child process through `worktree.run`."""

    def call(self, prompt: str, worktree: Worktree, config: WorkerConfig) -> str:
        """Run the child with the request on stdin; return its final message.

        Raises:
            WorkerError: the child could not run, failed, or answered badly.
        """
        request = WorkerRequest(
            profile=config.profile, model=config.model, prompt=prompt
        )
        try:
            result = worktree.run(
                child_argv(),
                timeout=config.timeout_seconds,
                stdin_text=request.model_dump_json(),
            )
        except RUNNER_ERRORS as error:
            logger.exception("the worker child could not run")
            raise WorkerError(f"the worker could not run: {error}") from error
        stderr_tail = result.stderr[-STDERR_TAIL_CHARACTERS:]
        if result.returncode != 0:
            raise WorkerError(
                f"the worker exited {result.returncode}; "
                f"its stderr ends:\n{stderr_tail}"
            )
        try:
            response = WorkerResponse.model_validate_json(result.stdout)
        except ValidationError as error:
            logger.exception("the worker's response is not valid")
            raise WorkerError(
                f"the worker's response is not valid ({error.error_count()} "
                f"errors); its stderr ends:\n{stderr_tail}"
            ) from error
        return response.final_message
