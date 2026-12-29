"""The report's `Did` and `Would do` lines (slice 102 design, D10). No I/O."""

from __future__ import annotations

from agent_pr_responder.errors import AgentPrResponderError
from agent_pr_responder.report_layout import labelled, listed
from agent_pr_responder.round import (
    PreparedRound,
    ReviewRequestDecision,
    RoundRun,
    WriteKind,
    WrittenRound,
    is_unrecorded_review,
    last_round,
    next_round_number,
)
from agent_pr_responder.round_record import Verdict
from agent_pr_responder.terminal_escape import escape_control_characters as escape

DID = "Did"
WOULD_DO = "Would do"


def actions_section(run: RoundRun) -> str:
    """What a real run did, or what a dry run would do."""
    if run.failure is None and not run.findings:
        heading = WOULD_DO if run.written is None else DID
        return labelled(heading, _short_run_line(run))
    if run.written is not None:
        return _did(run, run.written)
    if run.prepared is None:
        raise ValueError("a dry run with findings has a prepared round")
    return _would_do(run, run.prepared)


def _short_run_line(run: RoundRun) -> str:
    """The one line of a run that ended before a worktree was opened."""
    dry_run = run.written is None
    record = run.context.round_record
    last = last_round(record)
    # Only closing a crashed round ends a run before the findings are read.
    if run.selection is None and last is not None:
        verb = "close" if dry_run else "closed"
        return f"{verb} round {last.number}: handed to a person (crashed)"
    if is_unrecorded_review(run.review, record):
        number = next_round_number(record)
        verb = "write" if dry_run else "wrote"
        return f"{verb} the round record: round {number}, finished, nothing to answer"
    return "nothing: no review to record"


def _did(run: RoundRun, written: WrittenRound) -> str:
    lines = [_did_line(run, written, kind) for kind in written.writes]
    if written.record_error is not None:
        error = _first_line(written.record_error)
        lines.append(f"could not write the round record: {error}")
    section = listed(DID, lines)
    if written.record_url is None:
        return section
    return section + "\n" + labelled("Round record", escape(written.record_url))


def _did_line(run: RoundRun, written: WrittenRound, kind: WriteKind) -> str:
    match kind:
        case WriteKind.ROUND_STARTED:
            number = next_round_number(run.context.round_record)
            return f"wrote the round record: round {number}, started"
        case WriteKind.PUSH:
            branch = escape(run.context.pull_request.head_ref)
            commit = escape(_noted(written.commit, kind))
            return f"committed {commit}, and pushed to {branch} without force"
        case WriteKind.REPLIES:
            threads = _threads(written.replied)
            return f"replied on {threads} and resolved {written.resolved}"
        case WriteKind.REVIEW_DECISION:
            decision = _noted(written.review_request, kind)
            return _review_line(decision, dry_run=False)
        case WriteKind.ROUND_FINISHED:
            return "wrote the round record: finished"
        case WriteKind.HANDED_TO_PERSON:
            reason = escape(_noted(written.hand_off_reason, kind))
            return f"wrote the round record: handed to a person ({reason})"


def _noted[T](value: T | None, kind: WriteKind) -> T:
    """What a write's line names, which its writer noted with it."""
    if value is None:
        raise ValueError(f"the write {kind.value} was noted without its detail")
    return value


def _would_do(run: RoundRun, prepared: PreparedRound) -> str:
    if prepared.failure is not None:
        reason = _first_line(prepared.failure)
        return labelled(
            WOULD_DO, f"write the round record: handed to a person ({reason})"
        )
    number = next_round_number(run.context.round_record)
    entries = [] if prepared.answer is None else list(prepared.answer.findings.values())
    needs_person = any(entry.verdict is Verdict.NEEDS_PERSON for entry in entries)
    resolved = sum(entry.verdict is not Verdict.NEEDS_PERSON for entry in entries)
    lines = [f"write the round record: round {number}, started"]
    if prepared.change is not None:
        branch = escape(run.context.pull_request.head_ref)
        lines.append(f"commit, and push to {branch} without force")
    lines.append(f"reply on {_threads(len(entries))} and resolve {resolved}")
    if run.review_request is not None:
        lines.append(_review_line(run.review_request, dry_run=True))
    last = "handed to a person" if needs_person else "finished"
    lines.append(f"write the round record: {last}")
    return listed(WOULD_DO, lines)


def _review_line(decision: ReviewRequestDecision, *, dry_run: bool) -> str:
    if decision.reviewer is None:
        return f"review not requested: {decision.reason.value}"
    verb = "request" if dry_run else "requested"
    return f"{verb} a review from {escape(decision.reviewer)}"


def _threads(count: int) -> str:
    return f"{count} {'thread' if count == 1 else 'threads'}"


def _first_line(error: AgentPrResponderError) -> str:
    return escape(str(error).split("\n")[0])
