"""Run one of a round's commands in the worktree (design D8, D11)."""

from __future__ import annotations

import logging
from collections.abc import Sequence

from agent_pr_responder.errors import AgentPrResponderError
from agent_pr_responder.process import RUNNER_ERRORS
from agent_pr_responder.round.command_outcome import CommandOutcome
from agent_pr_responder.round.command_step import CommandStep
from agent_pr_responder.worker.prompt import cut_output
from agent_pr_responder.workspace import Worktree
from agent_pr_responder.workspace.clone_snapshot import compare_clone_snapshots

logger = logging.getLogger(__name__)


def run_round_command(
    worktree: Worktree,
    command: Sequence[str],
    *,
    step: CommandStep,
    attempt: int,
    timeout: float,
    clone_change_error: type[AgentPrResponderError],
    with_model_env: bool = False,
) -> CommandOutcome:
    """Run `command`; a clone change raises, a tree change is a recorded problem.

    `with_model_env` is for a command that calls the model itself.

    Raises:
        clone_change_error: the clone's snapshot changed; nothing later runs.
        WorkspaceError: the worktree or clone could not be read.
    """
    text = " ".join(command)
    baseline = worktree.tree_id()
    before = worktree.clone_snapshot()
    logger.info("%s: %s: started", step.value, text)
    exit_code: int | None = None
    problem: str | None = None
    output = ""
    try:
        result = worktree.run(command, timeout=timeout, with_model_env=with_model_env)
        exit_code = result.returncode
        output = cut_output(result.stdout + result.stderr)
    except RUNNER_ERRORS as error:
        # Recorded, not raised: the outcome carries the failure to the report.
        logger.exception("%s: %s could not run", step.value, text)
        problem = str(error)
    changed = compare_clone_snapshots(before, worktree.clone_snapshot())
    if changed:
        raise clone_change_error(
            f"{step.value} `{text}` changed the clone: {', '.join(changed)}"
        )
    tree = worktree.tree_id()
    if tree != baseline:
        paths = ", ".join(worktree.changed_paths(baseline, tree))
        tree_problem = f"`{text}` changed files in the worktree: {paths}"
        problem = tree_problem if problem is None else f"{problem}; {tree_problem}"
    outcome = CommandOutcome(tuple(command), step, attempt, exit_code, problem, output)
    logger.info("%s: %s: %s", step.value, text, describe_result(outcome))
    return outcome


def describe_result(outcome: CommandOutcome) -> str:
    """`passed`, `failed (exit N)`, or the problem."""
    if outcome.problem is not None:
        return outcome.problem
    if outcome.exit_code == 0:
        return "passed"
    return f"failed (exit {outcome.exit_code})"
