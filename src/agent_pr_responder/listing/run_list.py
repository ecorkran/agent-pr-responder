"""Judge the findings of a review and list them in one comment (slice 110, D7)."""

from __future__ import annotations

import logging
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import datetime

from agent_pr_responder.errors import (
    AgentPrResponderError,
    FindingError,
    WorkerError,
    WorkLimitError,
)
from agent_pr_responder.findings import Finding
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.listing.decide_list import ListStep
from agent_pr_responder.listing.list_answer import ListAnswer, ask_for_list
from agent_pr_responder.listing.list_context import (
    ListContext,
    ListSituation,
    read_list_situation,
)
from agent_pr_responder.listing.list_record import (
    ListedFinding,
    ListRecord,
    ListState,
)
from agent_pr_responder.listing.list_writer import ListWriter
from agent_pr_responder.round import close_crashed_round, hand_off_reason, record_writer
from agent_pr_responder.settings_source import SettingsSource
from agent_pr_responder.worker import Worker, WorkerCallKind
from agent_pr_responder.workspace import RunLock, Workspace, Worktree
from agent_pr_responder.workspace.clone_snapshot import compare_clone_snapshots

logger = logging.getLogger(__name__)

UNFINISHED_REASON = "the run that began to judge them did not finish"


@dataclass(frozen=True)
class ListRun:
    """What one run read, decided and wrote."""

    situation: ListSituation
    # What the comment holds now, or would hold after a dry run; None when the
    # comment was not touched.
    record: ListRecord | None
    comment_url: str | None
    failure: AgentPrResponderError | None
    dry_run: bool


def run_list(
    url: str,
    settings: SettingsSource,
    host: HostPort,
    workspace: Workspace,
    worker: Worker,
    now: Callable[[], datetime],
    *,
    asked: bool,
    may_judge: bool,
    dry_run: bool,
) -> ListRun:
    """Do what is due, reading everything again under the run lock.

    A crashed round is closed first. Without `may_judge`, the model is not called
    and the review stays due. A dry run calls it and writes nothing.

    A failure once the comment says `started` is written into it and carried in
    the result.

    Raises, with the review still due:
        The errors of `read_list_situation`, WorkspaceError (the lock), the
        host's and the workspace's before the comment says `started`.
        WorkLimitError: the job could not be counted; the comment is as before.
    """
    with workspace.run_lock() as lock:
        situation = read_list_situation(url, settings, host, now, asked=asked)
        run = _Listing(situation, host, workspace, worker, now(), dry_run)
        run.close_round()
        match situation.decision.step:
            case ListStep.IDLE:
                return run.untouched()
            case ListStep.CLOSE:
                return run.close_unfinished()
            case ListStep.CLEAR:
                return run.say_nothing_is_left()
            case ListStep.JUDGE:
                return run.judge(lock) if may_judge else run.untouched()


class _Listing:
    """One run, with what its steps share."""

    def __init__(
        self,
        situation: ListSituation,
        host: HostPort,
        workspace: Workspace,
        worker: Worker,
        started_at: datetime,
        dry_run: bool,
    ) -> None:
        self._situation = situation
        self._context: ListContext = situation.context
        self._host = host
        self._workspace = workspace
        self._worker = worker
        self._started_at = started_at
        self._dry_run = dry_run
        self._writer = ListWriter(host, situation.context)

    def close_round(self) -> None:
        """Hand a crashed round, from when its author had fixes, to a person."""
        crashed = self._situation.decision.crashed_round
        if crashed is not None and not self._dry_run:
            head = self._context.pull_request.head_sha
            writer = record_writer(self._host, self._context)
            close_crashed_round(writer, crashed, head)

    def untouched(self) -> ListRun:
        return self._run(None)

    def close_unfinished(self) -> ListRun:
        """Say that a run which was killed, or could not write its end, failed."""
        found = self._context.list_comment
        if found is None:
            raise ValueError("only a list comment can be unfinished")
        update = {"state": ListState.FAILED, "failure": UNFINISHED_REASON}
        return self._written(found.record.model_copy(update=update))

    def say_nothing_is_left(self) -> ListRun:
        return self._written(self._record(ListState.DONE))

    def judge(self, lock: RunLock) -> ListRun:
        """Say that the judging began, judge, and write what came of it."""
        started = self._record(ListState.STARTED)
        findings = self._situation.findings
        if isinstance(findings, FindingError):
            # The thread will be the same at the next poll, so this is the result.
            return self._run(self._finish(self._failed(started, findings)), findings)
        # Nothing is written before the worktree is there. A fetch that failed
        # leaves the review due.
        began = False
        try:
            settings = self._context.settings
            with self._workspace.open_worktree(
                self._context.pull_request, lock
            ) as worktree:
                self._write(started)
                began = True
                answer = ask_for_list(
                    lambda prompt: self._call(prompt, worktree),
                    findings or (),
                    settings.instructions,
                )
            result = self._record(ListState.DONE, _listed(findings or (), answer))
        except WorkLimitError:
            # Not a failure of the judging, which did not begin.
            logger.exception("%s was not judged", self._context.pull_request.url)
            self._put_back(started)
            raise
        except AgentPrResponderError as error:
            if not began:
                raise
            # Not raised: it is this review's result, so that the next poll does
            # not judge it again, and the caller gets it in the run.
            logger.exception(
                "judging the findings of %s failed", self._context.pull_request.url
            )
            return self._run(self._finish(self._failed(started, error)), error)
        try:
            self._write(result)
        except AgentPrResponderError as error:
            # The comment still says `started`, which counts as failed later.
            logger.exception("the result of %s was not written", self._context.ref)
            return self._run(result, error)
        return self._run(result)

    def _failed(self, started: ListRecord, error: AgentPrResponderError) -> ListRecord:
        workspace = self._workspace
        reason = hand_off_reason(error, workspace.state_dir, workspace.home)
        update = {"state": ListState.FAILED, "failure": reason}
        return started.model_copy(update=update)

    def _finish(self, failed: ListRecord) -> ListRecord:
        """Write a failure. When that fails too, the first one is reported."""
        try:
            self._write(failed)
        except AgentPrResponderError:
            # The comment still says `started`, which counts as failed later.
            logger.exception("the failure of %s was not written", self._context.ref)
        return failed

    def _call(self, prompt: str, worktree: Worktree) -> str:
        """One worker call, which must leave everything as it was."""
        before = worktree.clone_snapshot()
        message = self._worker.call(
            prompt, worktree, self._context.settings.worker, WorkerCallKind.LIST
        )
        changed = compare_clone_snapshots(before, worktree.clone_snapshot())
        if changed:
            raise WorkerError(f"the worker changed the clone: {', '.join(changed)}")
        if worktree.changed():
            raise WorkerError("the worker changed files, and it was only to judge")
        return message

    def _record(
        self, state: ListState, findings: tuple[ListedFinding, ...] = ()
    ) -> ListRecord:
        review = self._situation.review
        return ListRecord(
            state=state,
            review_id=None if review is None else review.id,
            head=self._context.pull_request.head_sha,
            started_at=self._started_at,
            findings=findings,
        )

    def _write(self, record: ListRecord) -> None:
        if not self._dry_run:
            self._writer.write(record)

    def _put_back(self, started: ListRecord) -> None:
        if self._dry_run:
            return
        try:
            self._writer.put_back(started)
        except AgentPrResponderError:
            # The caller raises why nothing was judged. The comment says
            # `started`, which counts as failed after its age.
            logger.exception("the list comment was not put back")

    def _written(self, record: ListRecord) -> ListRun:
        self._write(record)
        return self._run(record)

    def _run(
        self, record: ListRecord | None, failure: AgentPrResponderError | None = None
    ) -> ListRun:
        return ListRun(
            self._situation, record, self._writer.url, failure, self._dry_run
        )


def _listed(
    findings: Sequence[Finding], answer: ListAnswer
) -> tuple[ListedFinding, ...]:
    """Each finding with what the worker said of it."""
    return tuple(
        ListedFinding(
            thread_id=finding.thread_id,
            url=finding.url,
            path=finding.path,
            line=finding.line,
            verdict=answer.findings[finding.thread_id].verdict,
            explanation=answer.findings[finding.thread_id].explanation,
            suggestion=answer.findings[finding.thread_id].suggestion,
        )
        for finding in findings
    )
