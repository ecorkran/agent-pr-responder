"""The text `respond --dry-run` prints (design "Command output"). No I/O."""

from __future__ import annotations

from collections.abc import Sequence

from review_agent.config import RepositoryConfig
from review_agent.errors import ChecksFailedError
from review_agent.findings import Finding
from review_agent.round import (
    FIRST_ATTEMPT,
    SECOND_ATTEMPT,
    CommandOutcome,
    CommandStep,
    DryRound,
    PreparedRound,
)
from review_agent.round_record import Verdict
from review_agent.terminal_escape import escape_control_characters as escape
from review_agent.worker import WorkerAnswer

LABEL_WIDTH = 14
URL_INDENT = "    "
REPLY_INDENT = "        "
LIST_INDENT = "  "
NONE_CONFIGURED = "none configured"
NOT_REACHED = "not reached"
NOT_RUN_NO_CHANGE = "not run (no change)"
VERDICT_LABELS = {
    Verdict.FIXED: "fixed",
    Verdict.REJECTED: "rejected",
    Verdict.NEEDS_PERSON: "needs a person",
}


def render_respond_report(dry: DryRound) -> str:
    """Return the whole report for a dry round."""
    if dry.prepared is None:
        sections = [
            _header(dry, "nothing to answer"),
            _labelled("Would do", "write the round record: finished, nothing to do"),
        ]
        return "\n\n".join(sections) + "\n"
    prepared = dry.prepared
    sections = [
        _header(dry, _findings_count(dry)),
        _steps(dry, prepared),
        *_verdicts(dry.findings, prepared.answer),
        _change(prepared),
        _would_do(dry, prepared),
    ]
    return "\n\n".join(section for section in sections if section) + "\n"


def _round_number(dry: DryRound) -> int:
    """The number the round would get: one past the rounds already recorded."""
    record = dry.state.context.round_record.record
    return 1 + (0 if record is None else len(record.rounds))


def _header(dry: DryRound, findings: str) -> str:
    context = dry.state.context
    pull_request, operator = context.pull_request, context.operator
    number = _round_number(dry)
    return "\n".join(
        [
            _labelled(
                "Pull request",
                f"{escape(pull_request.url)}  ({pull_request.state.lower()})",
            ),
            _labelled(
                "Head",
                f"{escape(pull_request.head_ref)} @ {escape(pull_request.head_sha)}",
            ),
            _labelled(
                "Operator", f"{escape(operator.login)} on {escape(operator.host)}"
            ),
            _labelled(
                "Round",
                f"{number} of {context.repository.round_limit}   "
                "(dry run: nothing is written to the host)",
            ),
            _labelled("Findings", findings),
        ]
    )


def _findings_count(dry: DryRound) -> str:
    answered = sum(finding.answered for finding in dry.state.selection.findings)
    return f"{len(dry.findings)} to answer, {answered} already answered"


def _steps(dry: DryRound, prepared: PreparedRound) -> str:
    repository = dry.state.context.repository
    calls = prepared.worker_calls
    noun = "call" if len(calls) == 1 else "calls"
    reasons = ", ".join(reason.value for reason in calls)
    lines = [
        _labelled("Setup", _setup_line(repository, dry.setup)),
        _labelled("Worker", f"{len(calls)} {noun} ({reasons})"),
        _labelled("Own review", _own_review_line(repository, prepared)),
        *_check_lines(repository, prepared.outcomes),
        *(_labelled("Note", escape(note)) for note in prepared.notes),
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
        lines.append(_labelled(label, value))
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
        return _labelled("Change", summary) + "\n" + escape(change.diff).rstrip("\n")
    if prepared.changed is False:
        return _labelled("Change", "none")
    return _labelled("Change", "not read")


def _would_do(dry: DryRound, prepared: PreparedRound) -> str:
    if prepared.failure is not None:
        reason = escape(str(prepared.failure).split("\n")[0])
        return _labelled(
            "Would do", f"write the round record: handed to a person ({reason})"
        )
    number = _round_number(dry)
    entries = [] if prepared.answer is None else list(prepared.answer.findings.values())
    needs_person = any(entry.verdict is Verdict.NEEDS_PERSON for entry in entries)
    resolved = sum(entry.verdict is not Verdict.NEEDS_PERSON for entry in entries)
    lines = [f"write the round record: round {number}, started"]
    if prepared.change is not None:
        branch = escape(dry.state.context.pull_request.head_ref)
        lines.append(f"commit, and push to {branch} without force")
    noun = "thread" if len(entries) == 1 else "threads"
    lines.append(f"reply on {len(entries)} {noun} and resolve {resolved}")
    last = "handed to a person" if needs_person else "finished"
    lines.append(f"write the round record: {last}")
    return "Would do\n" + "\n".join(LIST_INDENT + line for line in lines)


def _labelled(label: str, value: str) -> str:
    return f"{label:<{LABEL_WIDTH}}{value}".rstrip()
