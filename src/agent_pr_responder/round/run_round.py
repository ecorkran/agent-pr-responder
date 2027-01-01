"""One run of a round on a pull request (slice 102 design, Data Flow)."""

from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import replace
from datetime import datetime

from agent_pr_responder.errors import FindingError
from agent_pr_responder.findings import unanswered_findings
from agent_pr_responder.host.port import HostPort, SubmittedReview
from agent_pr_responder.review_state import read_findings, read_round_context
from agent_pr_responder.round.answer_in_worktree import (
    answer_in_worktree,
    read_brings_review,
)
from agent_pr_responder.round.answered_review import answered_review
from agent_pr_responder.round.check_round_can_start import check_round_can_start
from agent_pr_responder.round.check_unattended_round import check_unattended_round
from agent_pr_responder.round.hand_off import record_hand_off
from agent_pr_responder.round.prepare_round import prepare_round
from agent_pr_responder.round.prepared_round import PreparedRound
from agent_pr_responder.round.real_run import RealRun
from agent_pr_responder.round.record_facts import next_round_number
from agent_pr_responder.round.record_writer import record_writer
from agent_pr_responder.round.review_request import (
    decide_review_request,
    may_request_copilot,
)
from agent_pr_responder.round.review_request_decision import ReviewRequestDecision
from agent_pr_responder.round.round_commands import run_setup
from agent_pr_responder.round.round_run import RoundRun
from agent_pr_responder.round.short_runs import (
    close_crashed_round,
    record_nothing_to_answer,
)
from agent_pr_responder.round.written_round import WrittenRound
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import Round, RoundState, Verdict
from agent_pr_responder.settings_source import SettingsSource
from agent_pr_responder.worker import Worker
from agent_pr_responder.workspace import RunLock, Workspace

logger = logging.getLogger(__name__)


def run_round(
    url: str,
    settings: SettingsSource,
    host: HostPort,
    workspace: Workspace,
    worker: Worker,
    now: Callable[[], datetime],
    *,
    dry_run: bool,
    unattended: bool,
) -> RoundRun:
    """Run one round on the pull request; a dry run writes nothing.

    The run lock is held from before the first read until the return. An
    `unattended` run, one nobody asked for, starts a round only for a due
    review and never after a hand-off; a crashed round is closed first.

    A real run records a `FindingError`, and every failure once the round has
    started, as a hand-off, and carries it in the result's `failure`, which
    the caller must raise.

    Raises, with nothing recorded:
        TargetError, ConfigError, RepositoryNotConfiguredError, WorkspaceError
        (the lock is held, or no commit identity), RoundRefusedError (also the
        unattended refusals of `check_unattended_round`), the host and command
        errors of the reads and of checking `gh` before a request to Copilot,
        HostWriteError from closing a crashed round or recording a review with
        nothing to answer, and WorkLimitError where `worker` counts what it
        starts. In a dry run also FindingError and the errors of preparing the
        round.
    """
    with workspace.run_lock() as lock:
        # Read before any host read: a round that cannot commit must not start.
        identity = None if dry_run else workspace.read_commit_identity()
        context = read_round_context(url, settings, host)
        # The refusal comes before the review threads are read.
        crashed = check_round_can_start(
            context.repository,
            context.participants,
            context.pull_request,
            context.round_record,
            now(),
        )
        real = None
        if identity is not None:
            writer = record_writer(host, context)
            real = RealRun(identity, writer, WrittenRound())
        run = _nothing_read(context, None if real is None else real.written)
        if crashed is not None:
            if real is not None:
                head = context.pull_request.head_sha
                close_crashed_round(real.writer, crashed, head)
            return run
        reviews = host.read_reviews(context.ref)
        review = answered_review(
            reviews, context.repository.reviewers, context.participants, context.ref
        )
        if unattended:
            check_unattended_round(context.round_record, review)
        started = _started_round(context, review, now())
        run = replace(run, review=review)
        try:
            selection = read_findings(context, host)
        except FindingError as error:
            if real is None:
                raise
            # Not raised: a second run would meet the same thread, so the round
            # is recorded, and the command raises it after the report.
            logger.exception("round %d cannot read its findings", started.number)
            record_hand_off(real, started, error, workspace)
            return replace(run, failure=error)
        findings = tuple(unanswered_findings(selection))
        run = replace(run, selection=selection, findings=findings)
        if not findings:
            if real is not None:
                record_nothing_to_answer(
                    real.writer, started, review, context.round_record
                )
            return run
        if may_request_copilot(context.repository, started.number):
            # Checked before the round is recorded: an old `gh` is this machine's
            # fault, and must not hand the pull request to a person.
            host.check_can_request_copilot()
        if real is None:
            return _preview(run, host, workspace, worker, lock, started.number)
        return answer_in_worktree(run, real, started, host, workspace, worker, lock)


def _nothing_read(context: RoundContext, written: WrittenRound | None) -> RoundRun:
    """The run as it stands once the round may start."""
    return RoundRun(
        context=context,
        selection=None,
        findings=(),
        review=None,
        setup=None,
        prepared=None,
        written=written,
        failure=None,
        review_request=None,
    )


def _started_round(
    context: RoundContext, review: SubmittedReview | None, started_at: datetime
) -> Round:
    """The round of this run as it starts: its number, review and head."""
    return Round(
        number=next_round_number(context.round_record),
        state=RoundState.STARTED,
        review_id=None if review is None else review.id,
        review_submitted_at=None if review is None else review.submitted_at,
        head_before=context.pull_request.head_sha,
        started_at=started_at,
    )


def _preview(
    run: RoundRun,
    host: HostPort,
    workspace: Workspace,
    worker: Worker,
    lock: RunLock,
    number: int,
) -> RoundRun:
    """Prepare the round and decide its review request, writing nothing."""
    repository, pull_request = run.context.repository, run.context.pull_request
    brings_review = read_brings_review(host, run.context, number)
    with workspace.open_worktree(pull_request, lock) as worktree:
        setup = run_setup(worktree, repository)
        prepared = prepare_round(
            run.findings, repository, worktree, worker, run.context.instructions
        )
    decision = _preview_decision(run, prepared, number, brings_review)
    return replace(run, setup=setup, prepared=prepared, review_request=decision)


def _preview_decision(
    run: RoundRun, prepared: PreparedRound, number: int, brings_review: bool | None
) -> ReviewRequestDecision | None:
    """The request a real run would make; None for a round that failed."""
    if prepared.failure is not None or prepared.answer is None:
        return None
    entries = prepared.answer.findings.values()
    return decide_review_request(
        run.context.repository,
        number,
        pushed=prepared.change is not None,
        needs_person=any(entry.verdict is Verdict.NEEDS_PERSON for entry in entries),
        pushes_bring_review=brings_review,
    )
