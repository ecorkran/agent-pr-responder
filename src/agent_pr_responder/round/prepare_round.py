"""Judge, fix, review and check one round in the worktree (Data Flow step 5)."""

from __future__ import annotations

import logging
from collections.abc import Sequence
from dataclasses import dataclass, field

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import (
    ChecksFailedError,
    OwnReviewError,
    WorkerError,
    WorkspaceError,
)
from agent_pr_responder.findings import Finding
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.round.command_outcome import (
    FIRST_ATTEMPT,
    SECOND_ATTEMPT,
    CommandOutcome,
)
from agent_pr_responder.round.prepared_round import PreparedRound, RoundFailure
from agent_pr_responder.round.round_commands import (
    own_review_ran,
    run_checks,
    run_own_review,
)
from agent_pr_responder.round.run_command import describe_result
from agent_pr_responder.round.worker_call_reason import WorkerCallReason
from agent_pr_responder.worker import (
    Worker,
    WorkerAnswer,
    WorkerCallKind,
    read_answer,
    validate_answer,
)
from agent_pr_responder.worker.failed_check import FailedCheck
from agent_pr_responder.worker.prompt import (
    after_failed_checks_prompt,
    after_own_review_prompt,
    first_prompt,
    retry_prompt,
)
from agent_pr_responder.workspace import Change, Worktree
from agent_pr_responder.workspace.clone_snapshot import (
    CloneSnapshot,
    compare_clone_snapshots,
)

logger = logging.getLogger(__name__)


@dataclass
class _Round:
    """The round so far, filled in as the steps run."""

    findings: Sequence[Finding]
    repository: RepositoryConfig
    worktree: Worktree
    worker: Worker
    instructions: PersonInstructions | None
    answer: WorkerAnswer | None = None
    changed: bool | None = None
    change: Change | None = None
    outcomes: list[CommandOutcome] = field(default_factory=list[CommandOutcome])
    calls: list[WorkerCallReason] = field(default_factory=list[WorkerCallReason])
    notes: list[str] = field(default_factory=list[str])


def prepare_round(
    findings: Sequence[Finding],
    repository: RepositoryConfig,
    worktree: Worktree,
    worker: Worker,
    instructions: PersonInstructions | None,
) -> PreparedRound:
    """Run the round's steps; the first failure ends it and is carried, not raised."""
    state = _Round(findings, repository, worktree, worker, instructions)
    failure: RoundFailure | None = None
    baseline: CloneSnapshot | None = None
    try:
        baseline = worktree.clone_snapshot()
        _run_steps(state)
    except (WorkerError, OwnReviewError, ChecksFailedError, WorkspaceError) as error:
        # Carried: the report prints the round so far, then the command raises it.
        logger.exception("the round failed")
        failure = error
        _read_change_after_failure(state, baseline)
    return PreparedRound(
        answer=state.answer,
        changed=state.changed,
        change=state.change,
        outcomes=tuple(state.outcomes),
        worker_calls=tuple(state.calls),
        notes=tuple(state.notes),
        failure=failure,
        baseline=baseline,
    )


def _run_steps(state: _Round) -> None:
    findings, repository, worktree = state.findings, state.repository, state.worktree
    instructions = state.instructions
    prompt = first_prompt(findings, instructions)
    message = _call_worker(state, WorkerCallReason.ANSWER, prompt)
    reading = read_answer(message, findings, worktree.changed())
    if not reading.valid:
        prompt = retry_prompt(findings, instructions, message, reading.reasons)
        message = _call_worker(state, WorkerCallReason.RETRY, prompt)
        reading = read_answer(message, findings, worktree.changed())
        if reading.answer is None or reading.reasons:
            raise WorkerError(
                "the worker's answer was not valid twice: " + "; ".join(reading.reasons)
            )
    state.answer = reading.answer
    if worktree.changed() and repository.own_review is not None:
        _own_review(state, repository.own_review)
    _checks(state)
    state.changed = worktree.changed()
    reasons = validate_answer(_answer(state), findings, state.changed)
    if reasons:
        raise WorkerError("the answer does not fit the worktree: " + "; ".join(reasons))
    if state.changed:
        state.change = worktree.read_change(worktree.tree_id())


def _read_change_after_failure(state: _Round, baseline: CloneSnapshot | None) -> None:
    """Read the change for the report, only when the clone is as the round found it.

    Staging runs git's filters, so a clone whose configuration changed is not
    read at all.
    """
    if baseline is None:
        return
    worktree = state.worktree
    try:
        if compare_clone_snapshots(baseline, worktree.clone_snapshot()):
            return
        state.changed = worktree.changed()
        if state.changed:
            state.change = worktree.read_change(worktree.tree_id())
    except WorkspaceError:
        # The round has already failed; the report says the change was not read.
        logger.exception("cannot read the change after the failure")


def _own_review(state: _Round, command: list[str]) -> None:
    timeout = state.repository.command_timeout_seconds
    outcome = run_own_review(state.worktree, command, timeout)
    state.outcomes.append(outcome)
    if not own_review_ran(outcome):
        raise OwnReviewError(
            f"own review `{outcome.text}` {describe_result(outcome)}; "
            f"its output ends:\n{outcome.output}"
        )
    prompt = after_own_review_prompt(
        state.findings, state.instructions, outcome.output, _answer(state)
    )
    _take_new_answer(state, WorkerCallReason.AFTER_OWN_REVIEW, prompt)


def _checks(state: _Round) -> None:
    worktree, repository = state.worktree, state.repository
    first = run_checks(worktree, repository, FIRST_ATTEMPT, state.outcomes)
    failed = [outcome for outcome in first if outcome.failed]
    if not failed:
        return
    reports = [
        FailedCheck(outcome.command, _check_output(outcome)) for outcome in failed
    ]
    prompt = after_failed_checks_prompt(
        state.findings, state.instructions, reports, _answer(state)
    )
    _take_new_answer(state, WorkerCallReason.AFTER_FAILED_CHECKS, prompt)
    second = run_checks(worktree, repository, SECOND_ATTEMPT, state.outcomes)
    still_failed = [outcome.text for outcome in second if outcome.failed]
    if still_failed:
        raise ChecksFailedError(
            "checks failed twice: " + ", ".join(f"`{text}`" for text in still_failed)
        )


def _check_output(outcome: CommandOutcome) -> str:
    if outcome.problem is None:
        return outcome.output
    return f"{outcome.problem}\n{outcome.output}"


def _take_new_answer(state: _Round, reason: WorkerCallReason, prompt: str) -> None:
    """Call the worker; a valid answer replaces the current one, else it is noted.

    An invalid answer whose call changed the worktree fails the round: the
    answer in use would no longer describe the change.
    """
    tree_before = state.worktree.tree_id()
    message = _call_worker(state, reason, prompt)
    reading = read_answer(message, state.findings, state.worktree.changed())
    if reading.answer is not None and not reading.reasons:
        state.answer = reading.answer
        return
    if state.worktree.tree_id() != tree_before:
        raise WorkerError(
            f"the answer {reason.value} was not valid, and its call changed the "
            "worktree: " + "; ".join(reading.reasons)
        )
    state.notes.append(
        f"the answer {reason.value} was not valid and was dropped: "
        + "; ".join(reading.reasons)
    )


def _call_worker(state: _Round, reason: WorkerCallReason, prompt: str) -> str:
    """One worker call; the clone is compared before the worktree is read."""
    worktree = state.worktree
    before = worktree.clone_snapshot()
    state.calls.append(reason)
    number = len(state.calls)
    logger.info("worker: call %d (%s): started", number, reason.value)
    message = state.worker.call(
        prompt, worktree, state.repository.worker, WorkerCallKind.FIX
    )
    changed = compare_clone_snapshots(before, worktree.clone_snapshot())
    if changed:
        raise WorkerError(f"the worker changed the clone: {', '.join(changed)}")
    logger.info("worker: call %d (%s): finished", number, reason.value)
    return message


def _answer(state: _Round) -> WorkerAnswer:
    if state.answer is None:
        raise WorkerError("no answer is in use")
    return state.answer
