"""What preparing a round gave, failed or not (design D11)."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.errors import (
    ChecksFailedError,
    OwnReviewError,
    WorkerError,
    WorkspaceError,
)
from agent_pr_responder.round.command_outcome import CommandOutcome
from agent_pr_responder.round.worker_call_reason import WorkerCallReason
from agent_pr_responder.worker import WorkerAnswer
from agent_pr_responder.workspace import Change, CloneSnapshot

RoundFailure = WorkerError | OwnReviewError | ChecksFailedError | WorkspaceError


@dataclass(frozen=True)
class PreparedRound:
    """The answer in use, the change, every outcome and call, and the failure.

    `worker_calls` holds each call's reason in order; its length is the
    number of worker calls. `changed` is None when the worktree was not read.
    `baseline` is the clone before the first worker call; None only when it
    could not be taken, which `failure` then says.
    """

    answer: WorkerAnswer | None
    changed: bool | None
    change: Change | None
    outcomes: tuple[CommandOutcome, ...]
    worker_calls: tuple[WorkerCallReason, ...]
    notes: tuple[str, ...]
    failure: RoundFailure | None
    baseline: CloneSnapshot | None
