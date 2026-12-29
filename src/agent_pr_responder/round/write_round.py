"""Commit, push, reply, resolve and record one prepared round (Data Flow 11)."""

from __future__ import annotations

import logging
from collections.abc import Sequence
from dataclasses import dataclass

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import (
    AgentPrResponderError,
    HostWriteError,
    PushFailedError,
    WorkspaceError,
)
from agent_pr_responder.findings import Finding
from agent_pr_responder.host.port import HostPort, PullRequest
from agent_pr_responder.round.commit_message import commit_message
from agent_pr_responder.round.hand_off_reason import needs_person_reason
from agent_pr_responder.round.prepared_round import PreparedRound
from agent_pr_responder.round.review_request import decide_review_request
from agent_pr_responder.round.write_kind import WriteKind
from agent_pr_responder.round.written_round import WrittenRound
from agent_pr_responder.round_record import (
    Round,
    RoundRecordWriter,
    RoundState,
    Verdict,
)
from agent_pr_responder.worker import WorkerAnswer
from agent_pr_responder.workspace import CommitIdentity, Worktree
from agent_pr_responder.workspace.clone_snapshot import compare_clone_snapshots

logger = logging.getLogger(__name__)

RESOLVING_VERDICTS = frozenset({Verdict.FIXED, Verdict.REJECTED})


@dataclass(frozen=True)
class _Writing:
    """What the writing steps share."""

    worktree: Worktree
    pull_request: PullRequest
    findings: Sequence[Finding]
    answer: WorkerAnswer
    writer: RoundRecordWriter
    host: HostPort
    written: WrittenRound


def write_round(
    *,
    worktree: Worktree,
    pull_request: PullRequest,
    prepared: PreparedRound,
    findings: Sequence[Finding],
    writer: RoundRecordWriter,
    host: HostPort,
    started: Round,
    repository: RepositoryConfig,
    identity: CommitIdentity,
    pushes_bring_review: bool | None,
    written: WrittenRound,
) -> None:
    """Make the round's writes in order, noting each in `written` as it succeeds.

    `prepared` is a round with no failure.

    Raises:
        WorkspaceError: the clone changed since the round began, or git failed.
        PushFailedError: the branch's head is not the round's commit.
        HostError: the branch's head cannot be read.
        HostWriteError: a reply or a resolve failed; it names the thread.
        The errors of the record writes and of the review request.
    """
    _check_clone_unchanged(worktree, prepared)
    if prepared.answer is None:
        raise WorkspaceError("the round has no answer to write")
    writing = _Writing(
        worktree, pull_request, findings, prepared.answer, writer, host, written
    )
    commit = None
    if prepared.change is not None:
        message = commit_message(started.number, findings, prepared.answer)
        commit = worktree.commit_change(prepared.change.tree, message, identity)
    verdicts = {
        finding.thread_id: prepared.answer.findings[finding.thread_id].verdict
        for finding in findings
    }
    round_ = started.model_copy(update={"verdicts": verdicts})
    _write_started(writing, round_)
    if commit is not None:
        round_ = _push(writing, round_, commit)
    _answer_threads(writing)
    waiting = sum(verdict is Verdict.NEEDS_PERSON for verdict in verdicts.values())
    decision = decide_review_request(
        repository,
        round_.number,
        pushed=commit is not None,
        needs_person=waiting > 0,
        pushes_bring_review=pushes_bring_review,
    )
    if decision.reviewer is not None:
        host.request_review(pull_request.ref, decision.reviewer)
    written.review_request = decision
    written.writes.append(WriteKind.REVIEW_DECISION)
    _write_last_state(writing, round_, waiting)


def _check_clone_unchanged(worktree: Worktree, prepared: PreparedRound) -> None:
    if prepared.baseline is None:
        raise WorkspaceError("there is no snapshot of the clone to compare with")
    changed = compare_clone_snapshots(prepared.baseline, worktree.clone_snapshot())
    if changed:
        raise WorkspaceError(
            f"the clone changed during the round: {', '.join(changed)}"
        )


def _write_started(writing: _Writing, round_: Round) -> None:
    writing.writer.write(round_)
    writing.written.wrote_record(round_, writing.writer.comment_url)
    writing.written.writes.append(WriteKind.ROUND_STARTED)


def _push(writing: _Writing, round_: Round, commit: str) -> Round:
    """Push, ask the host whether it arrived, and record the new head."""
    ref, branch = writing.pull_request.ref, writing.pull_request.head_ref
    push_error: PushFailedError | None = None
    try:
        writing.worktree.push(commit, branch)
    except PushFailedError as error:
        # A push that timed out may have arrived: the host's head decides.
        logger.exception("the push failed; reading the branch's head")
        push_error = error
    head = writing.host.read_branch_head(ref, branch)
    if head != commit:
        if push_error is not None:
            raise push_error
        found = "does not exist" if head is None else f"is at {head}"
        raise PushFailedError(
            f"the push of {commit} did not arrive: the branch {branch} {found}"
        )
    pushed = round_.model_copy(update={"head_after": commit})
    writing.written.commit = commit
    writing.written.writes.append(WriteKind.PUSH)
    # Kept before the write: a hand-off names the pushed commit even if it fails.
    writing.written.round = pushed
    writing.writer.write(pushed)
    return pushed


def _answer_threads(writing: _Writing) -> None:
    ref = writing.pull_request.ref
    for finding in writing.findings:
        entry = writing.answer.findings[finding.thread_id]
        try:
            writing.host.reply_to_thread(ref, finding.thread_id, entry.reply)
            writing.written.count_reply()
            if entry.verdict in RESOLVING_VERDICTS:
                writing.host.resolve_thread(ref, finding.thread_id)
                writing.written.resolved += 1
        except AgentPrResponderError as error:
            # Raised again naming the thread, which a runner's error does not.
            logger.exception("answering thread %s failed", finding.thread_id)
            raise HostWriteError(
                f"answering thread {finding.thread_id} failed: {error}"
            ) from error


def _write_last_state(writing: _Writing, round_: Round, waiting: int) -> None:
    if waiting:
        reason = needs_person_reason(waiting, len(writing.findings))
        update = {"state": RoundState.HANDED_TO_PERSON, "reason": reason}
        kind = WriteKind.HANDED_TO_PERSON
    else:
        reason = None
        update = {"state": RoundState.FINISHED}
        kind = WriteKind.ROUND_FINISHED
    last = round_.model_copy(update=update)
    writing.writer.write(last)
    writing.written.wrote_record(last, writing.writer.comment_url)
    writing.written.hand_off_reason = reason
    writing.written.writes.append(kind)
