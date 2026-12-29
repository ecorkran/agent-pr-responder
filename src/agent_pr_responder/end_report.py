"""The text `end` prints (slice 104 design, D7). No I/O."""

from __future__ import annotations

from pathlib import Path

from agent_pr_responder.config import MergeOff, merge_method_hint, repository_key
from agent_pr_responder.end import EndKind, EndRun, answered_threads
from agent_pr_responder.report_layout import labelled
from agent_pr_responder.round_record import OutcomeResult, Round
from agent_pr_responder.terminal_escape import escape_control_characters as escape

NOT_READ = "not read (the pull request was already merging)"
NO_CHECK_STATE = "none"

# What each outcome says, in the last line of a real run.
RESULT_LABELS = {
    OutcomeResult.MERGING: "Merging",
    OutcomeResult.MERGED: "Merged",
    OutcomeResult.READY: "Ready",
    OutcomeResult.HANDED_TO_PERSON: "Handed to a person",
}
WAITING_LABEL = "Waiting"
WOULD_LABELS = {
    EndKind.WAIT: "Would wait",
    EndKind.PASS: "Would pass",
    EndKind.HAND_OFF: "Would hand to a person",
}


def render_end_report(run: EndRun, config_path: Path) -> str:
    """Return the whole report for a run."""
    lines = [*_header(run), *_reads(run), labelled("Decision", _decision(run))]
    lines.append(labelled("Result", _result(run, config_path)))
    return "\n".join(lines) + "\n"


def _header(run: EndRun) -> list[str]:
    context = run.context
    pull_request = context.pull_request
    rounds = _rounds(run)
    return [
        labelled(
            "Pull request",
            f"{escape(pull_request.url)}  ({pull_request.state.lower()})",
        ),
        labelled(
            "Head", f"{escape(pull_request.head_ref)} @ {escape(pull_request.head_sha)}"
        ),
        labelled(
            "Rounds",
            f"{len(rounds)} of {context.repository.round_limit}, "
            f"the last {run.last_round.state.value}",
        ),
    ]


def _rounds(run: EndRun) -> list[Round]:
    record = run.context.round_record.record
    if record is None:
        # check_loop_ended refuses a missing record, so no run has one.
        raise ValueError("an end run has a round record")
    return record.rounds


def _reads(run: EndRun) -> list[str]:
    return [
        labelled("Threads", _threads(run)),
        labelled("Checks", _checks(run)),
        labelled("Merge state", _merge_state(run)),
    ]


def _threads(run: EndRun) -> str:
    if run.threads is None:
        return NOT_READ
    answered = answered_threads(_rounds(run), run.threads)
    resolved = sum(thread.is_resolved for thread in answered)
    return f"{len(answered)} answered, {resolved} resolved"


def _checks(run: EndRun) -> str:
    if run.readiness is None:
        return NOT_READ
    checks = run.readiness.checks
    return NO_CHECK_STATE if checks is None else checks.value


def _merge_state(run: EndRun) -> str:
    if run.readiness is None:
        return NOT_READ
    return run.readiness.merge_state.value


def _decision(run: EndRun) -> str:
    decision = run.decision
    return f"{decision.kind.value.replace('_', ' ')}: {escape(decision.reason)}"


def _result(run: EndRun, config_path: Path) -> str:
    """The last line: what was done, or with `--dry-run` what would be."""
    if run.dry_run:
        return _would(run, config_path)
    if run.outcome is None:
        return f"{WAITING_LABEL}: {escape(run.decision.reason)}"
    label = RESULT_LABELS[run.outcome.result]
    if run.outcome.result is OutcomeResult.READY:
        return f"{label}: {_ready_sentence(run, config_path)}"
    if run.outcome.result is OutcomeResult.MERGED:
        return f"{label} ({run.context.repository.merge_by})"
    reason = escape(run.outcome.reason or "")
    return f"{label}: {reason}" if reason else label


def _would(run: EndRun, config_path: Path) -> str:
    label = WOULD_LABELS[run.decision.kind]
    if run.decision.kind is not EndKind.PASS:
        return f"{label}: {escape(run.decision.reason)}; nothing written"
    if run.context.repository.merge_by is None:
        return f"{label}: record ready{ready_hint_suffix(run, config_path)}"
    return f"{label}: merge by {run.context.repository.merge_by}"


def _ready_sentence(run: EndRun, config_path: Path) -> str:
    return f"{escape(run.decision.reason)}{ready_hint_suffix(run, config_path)}"


def ready_hint_suffix(run: EndRun, config_path: Path) -> str:
    """What a ready line ends with: `; ` and how to turn merging on.

    Empty where the section refuses merging: someone already chose not to.
    """
    if run.context.repository.merge_method is MergeOff.NONE:
        return ""
    return f"; {merge_method_hint(repository_key(run.context.ref), config_path)}"
