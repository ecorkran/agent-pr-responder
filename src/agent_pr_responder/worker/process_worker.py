"""The worker as a child process in the worktree (design D7, Parent)."""

from __future__ import annotations

import logging
import sys

from pydantic import ValidationError

from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.errors import WorkerError
from agent_pr_responder.process import RUNNER_ERRORS, stderr_tail
from agent_pr_responder.worker.call_kind import WorkerCallKind
from agent_pr_responder.worker.worker_request import WorkerRequest
from agent_pr_responder.worker.worker_response import WorkerResponse
from agent_pr_responder.workspace import Worktree

logger = logging.getLogger(__name__)

CHILD_MODULE = "agent_pr_responder.worker.child"


def child_argv() -> list[str]:
    """The child's command: this interpreter, isolated from the worktree's path."""
    return [sys.executable, "-I", "-m", CHILD_MODULE]


class ProcessWorker:
    """Runs each call as a new child process through `worktree.run`."""

    def call(
        self,
        prompt: str,
        worktree: Worktree,
        config: WorkerConfig,
        kind: WorkerCallKind,
    ) -> str:
        """Run the child with the request on stdin; return its final message.

        Raises:
            WorkerError: the child could not run, failed, or answered badly.
        """
        request = WorkerRequest(
            kind=kind, profile=config.profile, model=config.model, prompt=prompt
        )
        try:
            result = worktree.run(
                child_argv(),
                timeout=config.timeout_seconds,
                stdin_text=request.model_dump_json(),
                with_model_env=True,
            )
        except RUNNER_ERRORS as error:
            logger.exception("the worker child could not run")
            raise WorkerError(f"the worker could not run: {error}") from error
        stderr_end = stderr_tail(result)
        if result.returncode != 0:
            raise WorkerError(
                f"the worker exited {result.returncode}; its stderr ends:\n{stderr_end}"
            )
        try:
            response = WorkerResponse.model_validate_json(result.stdout)
        except ValidationError as error:
            logger.exception("the worker's response is not valid")
            raise WorkerError(
                f"the worker's response is not valid ({error.error_count()} "
                f"errors); its stderr ends:\n{stderr_end}"
            ) from error
        return response.final_message
