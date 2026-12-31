"""A real round with findings, from the worktree to its last state (Data Flow)."""

from __future__ import annotations

import logging
from dataclasses import replace

from agent_pr_responder.errors import AgentPrResponderError, WorkLimitError
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.round.command_outcome import CommandOutcome
from agent_pr_responder.round.hand_off import record_hand_off
from agent_pr_responder.round.prepare_round import prepare_round
from agent_pr_responder.round.prepared_round import PreparedRound
from agent_pr_responder.round.real_run import RealRun
from agent_pr_responder.round.review_request import needs_rules_read
from agent_pr_responder.round.round_commands import run_setup
from agent_pr_responder.round.round_run import RoundRun
from agent_pr_responder.round.write_round import write_round
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import Round
from agent_pr_responder.worker import Worker
from agent_pr_responder.workspace import RunLock, Workspace

logger = logging.getLogger(__name__)


def read_brings_review(
    host: HostPort, context: RoundContext, round_number: int
) -> bool | None:
    """Whether a push already brings a review; None when that decides nothing.

    Raises:
        HostError: the base branch's rules cannot be read.
    """
    if not needs_rules_read(context.repository, round_number):
        return None
    return host.pushes_bring_review(context.pull_request)


def answer_in_worktree(
    run: RoundRun,
    real: RealRun,
    started: Round,
    host: HostPort,
    workspace: Workspace,
    worker: Worker,
    lock: RunLock,
) -> RoundRun:
    """Prepare and write the round; any failure is recorded as a hand-off.

    Raises:
        WorkLimitError: the round could not be counted; nothing was written.
    """
    context = run.context
    repository, pull_request = context.repository, context.pull_request
    setup: CommandOutcome | None = None
    prepared: PreparedRound | None = None
    failure: AgentPrResponderError | None = None
    try:
        brings_review = read_brings_review(host, context, started.number)
        with workspace.open_worktree(pull_request, lock) as worktree:
            setup = run_setup(worktree, repository)
            prepared = prepare_round(
                run.findings, repository, worktree, worker, context.instructions
            )
            if prepared.failure is not None:
                failure = prepared.failure
                record_hand_off(real, started, failure, workspace)
            else:
                write_round(
                    worktree=worktree,
                    pull_request=pull_request,
                    prepared=prepared,
                    findings=run.findings,
                    writer=real.writer,
                    host=host,
                    started=started,
                    repository=repository,
                    identity=real.identity,
                    pushes_bring_review=brings_review,
                    written=real.written,
                )
    except WorkLimitError:
        # Not a hand-off: the model was not called and nothing is written yet,
        # so the review stays due for when jobs can be counted again.
        logger.exception("round %d was not started", started.number)
        raise
    except AgentPrResponderError as error:
        # A deliberate exception to the re-raise rule (design D8): the round
        # started, so its end is recorded and the error returned in `failure`.
        # The caller of `run_round` must raise it, after the report.
        logger.exception("round %d failed", started.number)
        failure = failure or error
        record_hand_off(real, started, failure, workspace)
    return replace(run, setup=setup, prepared=prepared, failure=failure)
