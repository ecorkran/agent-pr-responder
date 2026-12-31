"""Apply the end rule to one pull request (slice 104 design, Data Flow, D3, D4)."""

from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime

from agent_pr_responder.end.check_loop_ended import check_loop_ended
from agent_pr_responder.end.decide_end import (
    EndDecision,
    EndKind,
    decide_end,
    head_moved_reason,
)
from agent_pr_responder.errors import AgentPrResponderError, RoundRefusedError
from agent_pr_responder.host.port import (
    HostPort,
    MergeMethod,
    MergeReadiness,
    PullRequestState,
    ReviewThread,
)
from agent_pr_responder.review_state import read_round_context
from agent_pr_responder.round import hand_off_reason, record_writer
from agent_pr_responder.round_context import RoundContext, begun_by_owner
from agent_pr_responder.round_record import (
    Outcome,
    OutcomeResult,
    Round,
    RoundRecordWriter,
)
from agent_pr_responder.settings_source import SettingsSource
from agent_pr_responder.workspace import Workspace

logger = logging.getLogger(__name__)

MERGE_ACCEPTED_REASON = "the merge was accepted and the pull request is not merged"


def merge_not_confirmed_reason(head: str) -> str:
    """The hand-off for a `merging` marker the pull request is still open under."""
    return f"a merge at {head} was not confirmed; the pull request is not merged"


@dataclass(frozen=True)
class EndRun:
    """What one application of the end rule read, decided and wrote."""

    context: RoundContext
    last_round: Round
    # None where the run stopped before reading them (the `merging` path).
    threads: tuple[ReviewThread, ...] | None
    readiness: MergeReadiness | None
    decision: EndDecision
    # The outcome written; None when nothing was.
    outcome: Outcome | None
    dry_run: bool


def end_pull_request(
    url: str,
    settings: SettingsSource,
    host: HostPort,
    workspace: Workspace,
    now: Callable[[], datetime],
    *,
    dry_run: bool,
) -> EndRun:
    """Wait, pass or hand off the pull request at `url`; a dry run writes nothing.

    The run lock is held from before the first read until the return.

    Raises:
        The errors of `read_round_context`, WorkspaceError (the lock),
        RoundRefusedError (D1, with nothing read further), the host errors of
        the reads before the decision, and the write's error when an outcome
        cannot be written. After a merge, the error of the read of the pull
        request: the record then holds `merging`.
    """
    with workspace.run_lock():
        context = read_round_context(url, settings, host)
        if context.owner_record is not None:
            raise RoundRefusedError(f"{url}: {begun_by_owner(context.owner_record)}")
        last = check_loop_ended(
            context.repository,
            context.participants,
            context.pull_request,
            context.round_record,
        )
        ending = _Ending(context, last, host, workspace, now, dry_run)
        if last.outcome is not None:
            return ending.close_merging(last.outcome.head)
        return ending.apply()


class _Ending:
    """One application of the rule, with what its steps share."""

    def __init__(
        self,
        context: RoundContext,
        last: Round,
        host: HostPort,
        workspace: Workspace,
        now: Callable[[], datetime],
        dry_run: bool,
    ) -> None:
        self._context = context
        self._last = last
        self._host = host
        self._workspace = workspace
        self._now = now
        self._dry_run = dry_run
        self._writer: RoundRecordWriter | None = None

    def close_merging(self, merging_head: str) -> EndRun:
        """A `merging` marker on an open pull request: a hand-off, no merge (D4)."""
        decision = EndDecision(
            EndKind.HAND_OFF, merge_not_confirmed_reason(merging_head)
        )
        outcome = None if self._dry_run else self._write_hand_off(decision.reason)
        return self._run(None, None, decision, outcome)

    def apply(self) -> EndRun:
        """Read, decide, and write what the decision says."""
        ref = self._context.ref
        threads = tuple(self._host.read_review_threads(ref))
        readiness = self._host.read_merge_readiness(ref)
        decision = decide_end(self._context, self._last, threads, readiness)
        outcome = None
        if not self._dry_run and decision.kind is EndKind.HAND_OFF:
            outcome = self._write_hand_off(decision.reason)
        elif not self._dry_run and decision.kind is EndKind.PASS:
            outcome = self._pass()
        return self._run(threads, readiness, decision, outcome)

    def _pass(self) -> Outcome:
        """Record `ready`, or merge where the repository has a merge method."""
        method = self._context.repository.merge_by
        if method is None:
            return self._record_ready()
        self._write(OutcomeResult.MERGING)
        error = self._merge(method)
        # Read after the call whether it returned or raised: the host decides.
        pull_request = self._host.read_pull_request(self._context.ref)
        if pull_request.state is PullRequestState.MERGED:
            return self._write(OutcomeResult.MERGED)
        reason = MERGE_ACCEPTED_REASON if error is None else self._reason_of(error)
        return self._write_hand_off(reason)

    def _record_ready(self) -> Outcome:
        """Record `ready`, or a hand-off if the head moved since it was judged.

        The host has no conditional comment write, so a push between this read
        and the write still records `ready`: the window is narrowed, not closed.
        """
        judged = self._context.pull_request.head_sha
        found = self._host.read_pull_request(self._context.ref).head_sha
        if found != judged:
            return self._write_hand_off(head_moved_reason(judged, found))
        return self._write(OutcomeResult.READY)

    def _merge(self, method: MergeMethod) -> AgentPrResponderError | None:
        """Call the merge; return the error it raised, if any."""
        try:
            self._host.merge(
                self._context.ref, method, self._context.pull_request.head_sha
            )
        except AgentPrResponderError as error:
            # Kept, not raised (D3): a timeout may still have merged, so the
            # read of the pull request that follows decides.
            logger.exception(
                "the merge call of %s failed", self._context.pull_request.url
            )
            return error
        return None

    def _reason_of(self, error: AgentPrResponderError) -> str:
        return hand_off_reason(error, self._workspace.state_dir, self._workspace.home)

    def _write_hand_off(self, reason: str) -> Outcome:
        return self._write(OutcomeResult.HANDED_TO_PERSON, reason)

    def _write(self, result: OutcomeResult, reason: str | None = None) -> Outcome:
        """Write an outcome on the judged head and return it."""
        outcome = Outcome(
            result=result,
            head=self._context.pull_request.head_sha,
            reason=reason,
            decided_at=self._now(),
        )
        if self._writer is None:
            self._writer = record_writer(self._host, self._context)
        self._writer.write_outcome(outcome)
        return outcome

    def _run(
        self,
        threads: tuple[ReviewThread, ...] | None,
        readiness: MergeReadiness | None,
        decision: EndDecision,
        outcome: Outcome | None,
    ) -> EndRun:
        return EndRun(
            context=self._context,
            last_round=self._last,
            threads=threads,
            readiness=readiness,
            decision=decision,
            outcome=outcome,
            dry_run=self._dry_run,
        )
