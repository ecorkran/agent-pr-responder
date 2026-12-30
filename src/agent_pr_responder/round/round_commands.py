"""The setup command, the own review and the checks (design D9, D11)."""

from __future__ import annotations

from agent_pr_responder.config import OwnReviewPlaceholder, RepositoryConfig
from agent_pr_responder.errors import (
    ChecksFailedError,
    OwnReviewError,
    SetupFailedError,
)
from agent_pr_responder.round.command_outcome import FIRST_ATTEMPT, CommandOutcome
from agent_pr_responder.round.command_step import CommandStep
from agent_pr_responder.round.run_command import describe_result, run_round_command
from agent_pr_responder.workspace import Worktree

OWN_REVIEW_RAN_EXIT_CODES = frozenset({0, 2})


def run_setup(
    worktree: Worktree, repository: RepositoryConfig
) -> CommandOutcome | None:
    """Run the setup command, when configured.

    Raises:
        SetupFailedError: it failed, or it changed the clone.
    """
    if repository.setup is None:
        return None
    outcome = run_round_command(
        worktree,
        repository.setup,
        step=CommandStep.SETUP,
        attempt=FIRST_ATTEMPT,
        timeout=repository.command_timeout_seconds,
        clone_change_error=SetupFailedError,
    )
    if outcome.failed:
        raise SetupFailedError(
            f"setup `{outcome.text}` {describe_result(outcome)}; "
            f"its output ends:\n{outcome.output}"
        )
    return outcome


def run_own_review(
    worktree: Worktree, command: list[str], timeout: float
) -> CommandOutcome:
    """Commit a snapshot and run the own review on it, placeholders replaced.

    Raises:
        OwnReviewError: it changed the clone.
    """
    change = worktree.snapshot_commit()
    values = {
        OwnReviewPlaceholder.WORKTREE: str(worktree.path),
        OwnReviewPlaceholder.HEAD: worktree.head_sha,
        OwnReviewPlaceholder.CHANGE: change,
    }
    arguments: list[str] = []
    for argument in command:
        for placeholder, value in values.items():
            argument = argument.replace(f"{{{placeholder.value}}}", value)
        arguments.append(argument)
    return run_round_command(
        worktree,
        arguments,
        step=CommandStep.OWN_REVIEW,
        attempt=FIRST_ATTEMPT,
        timeout=timeout,
        clone_change_error=OwnReviewError,
        with_model_env=True,
    )


def own_review_ran(outcome: CommandOutcome) -> bool:
    """Exit 0 or 2 with no problem: the review ran and its output is usable."""
    return outcome.problem is None and outcome.exit_code in OWN_REVIEW_RAN_EXIT_CODES


def run_checks(
    worktree: Worktree,
    repository: RepositoryConfig,
    attempt: int,
    outcomes: list[CommandOutcome],
) -> list[CommandOutcome]:
    """Run every check, appending each outcome to `outcomes` as it returns.

    Returns this run's outcomes. Raises:
        ChecksFailedError: a check changed the clone.
    """
    this_run: list[CommandOutcome] = []
    for check in repository.checks:
        outcome = run_round_command(
            worktree,
            check,
            step=CommandStep.CHECK,
            attempt=attempt,
            timeout=repository.command_timeout_seconds,
            clone_change_error=ChecksFailedError,
        )
        outcomes.append(outcome)
        this_run.append(outcome)
    return this_run
