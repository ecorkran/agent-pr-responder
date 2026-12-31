"""The text `respond` prints (design "Command output"). No I/O."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import ChecksFailedError
from agent_pr_responder.findings import Finding
from agent_pr_responder.report_actions import actions_section
from agent_pr_responder.report_layout import labelled
from agent_pr_responder.round import (
    FIRST_ATTEMPT,
    SECOND_ATTEMPT,
    CommandOutcome,
    CommandStep,
    PreparedRound,
    RoundRun,
    last_round,
    next_round_number,
)
from agent_pr_responder.round_record import Verdict
from agent_pr_responder.terminal_escape import escape_control_characters as escape
from agent_pr_responder.worker import WorkerAnswer

URL_INDENT = "    "
REPLY_INDENT = "        "
NONE_CONFIGURED = "none configured"
NOT_REACHED = "not reached"
NOT_RUN_NO_CHANGE = "not run (no change)"
VERDICT_LABELS = {
    Verdict.FIXED: "fixed",
    Verdict.REJECTED: "rejected",
    Verdict.NEEDS_PERSON: "needs a person",
}


def render_respond_report(run: RoundRun) -> str:
    """Return the whole report for a run."""
    sections = [_header(run)]
    if run.prepared is not None:
        sections += [
            _steps(run, run.prepared),
            *_verdicts(run.findings, run.prepared.answer),
            _change(run.prepared),
        ]
    sections.append(actions_section(run))
    return "\n\n".join(section for section in sections if section) + "\n"


def _round_number(run: RoundRun) -> int:
    """The round this run is about: the crashed one it closed, else the next."""
    record = run.context.round_record
    last = last_round(record)
    if run.selection is None and run.failure is None and last is not None:
        return last.number
    return next_round_number(record)


def _header(run: RoundRun) -> str:
    context = run.context
    pull_request, participants = context.pull_request, context.participants
    round_ = f"{_round_number(run)} of {context.repository.round_limit}"
    if run.written is None:
        round_ += "   (dry run: nothing is written to the host)"
    return "\n".join(
        [
            labelled(
                "Pull request",
                f"{escape(pull_request.url)}  ({pull_request.state.lower()})",
            ),
            labelled(
                "Head",
                f"{escape(pull_request.head_ref)} @ {escape(pull_request.head_sha)}",
            ),
            labelled(
                "Operator",
                f"{escape(participants.writer)} on {escape(participants.host)}",
            ),
            labelled("Round", round_),
            labelled("Findings", _findings_count(run)),
        ]
    )


def _findings_count(run: RoundRun) -> str:
    if run.selection is None:
        return "not read"
    if not run.findings:
        return "nothing to answer"
    answered = sum(finding.answered for finding in run.selection.findings)
    return f"{len(run.findings)} to answer, {answered} already answered"


def _steps(run: RoundRun, prepared: PreparedRound) -> str:
    repository = run.context.repository
    calls = prepared.worker_calls
    noun = "call" if len(calls) == 1 else "calls"
    reasons = ", ".join(reason.value for reason in calls)
    lines = [
        labelled("Setup", _setup_line(repository, run.setup)),
        labelled("Worker", f"{len(calls)} {noun} ({reasons})"),
        labelled("Own review", _own_review_line(repository, prepared)),
        *_check_lines(repository, prepared.outcomes),
        *(labelled("Note", escape(note)) for note in prepared.notes),
    ]
    return "\n".join(lines)


def _setup_line(repository: RepositoryConfig, outcome: CommandOutcome | None) -> str:
    if repository.setup is None:
        return NONE_CONFIGURED
    if outcome is None:
        return NOT_REACHED
    return f"{escape(outcome.text)}: {_result(outcome)}"


def _own_review_line(repository: RepositoryConfig, prepared: PreparedRound) -> str:
    if repository.own_review is None:
        return NONE_CONFIGURED
    for outcome in prepared.outcomes:
        if outcome.step is CommandStep.OWN_REVIEW:
            if outcome.problem is not None:
                return f"{escape(outcome.text)}: {escape(outcome.problem)}"
            return f"{escape(outcome.text)}: exit {outcome.exit_code}"
    checks_reached = any(o.step is CommandStep.CHECK for o in prepared.outcomes)
    failure = prepared.failure
    if failure is None or checks_reached or isinstance(failure, ChecksFailedError):
        return NOT_RUN_NO_CHANGE
    return NOT_REACHED


def _check_lines(
    repository: RepositoryConfig, outcomes: Sequence[CommandOutcome]
) -> list[str]:
    checks = [o for o in outcomes if o.step is CommandStep.CHECK]
    lines: list[str] = []
    for index, command in enumerate(repository.checks):
        runs = [o for o in checks if o.command == tuple(command)]
        first = [o for o in runs if o.attempt == FIRST_ATTEMPT]
        second = [o for o in runs if o.attempt == SECOND_ATTEMPT]
        text = escape(" ".join(command))
        if not first:
            value = f"{text}: {NOT_REACHED}"
        elif not second:
            value = f"{text}: {_result(first[0])}"
        else:
            value = f"{text}: {_result(first[0])}, then {_result(second[0])}"
        label = "Checks" if index == 0 else ""
        lines.append(labelled(label, value))
    return lines


def _result(outcome: CommandOutcome) -> str:
    if outcome.problem is not None:
        return escape(outcome.problem)
    if outcome.exit_code == 0:
        return "passed"
    return f"failed (exit {outcome.exit_code})"


def _verdicts(findings: Sequence[Finding], answer: WorkerAnswer | None) -> list[str]:
    if answer is None:
        return []
    blocks: list[str] = []
    for number, finding in enumerate(findings, start=1):
        entry = answer.findings.get(finding.thread_id)
        if entry is None:
            continue
        location = escape(finding.path)
        if finding.line is not None:
            location += f":{finding.line}"
        heading = (
            f"[{number}] {escape(finding.thread_id)}  {location}  "
            f"{VERDICT_LABELS[entry.verdict]}"
        )
        reply = [
            REPLY_INDENT + line if line else ""
            for line in escape(entry.reply).split("\n")
        ]
        blocks.append("\n".join([heading, URL_INDENT + escape(finding.url), *reply]))
    return blocks


def _change(prepared: PreparedRound) -> str:
    change = prepared.change
    if change is not None:
        stat_lines = change.stat.strip().splitlines()
        summary = escape(stat_lines[-1].strip()) if stat_lines else ""
        return labelled("Change", summary) + "\n" + escape(change.diff).rstrip("\n")
    if prepared.changed is False:
        return labelled("Change", "none")
    return labelled("Change", "not read")
