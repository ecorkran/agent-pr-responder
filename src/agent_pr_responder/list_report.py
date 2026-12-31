"""The text of a run that listed findings (slice 110 design, D11). No I/O."""

from __future__ import annotations

from agent_pr_responder.listing.list_record import ListedFinding, ListRecord, ListState
from agent_pr_responder.listing.list_verdict import ListVerdict
from agent_pr_responder.listing.run_list import ListRun
from agent_pr_responder.report_layout import labelled, writer_lines
from agent_pr_responder.terminal_escape import escape_control_characters as escape

VERDICT_LABELS = {
    ListVerdict.REAL: "to fix",
    ListVerdict.NOT_REAL: "dropped",
    ListVerdict.NEEDS_PERSON: "needs a person",
}
TEXT_INDENT = "    "


def render_list_report(run: ListRun) -> str:
    """Return the whole report for a run."""
    context = run.situation.context
    pull_request = context.pull_request
    header = [
        labelled(
            "Pull request",
            f"{escape(pull_request.url)}  ({pull_request.state.lower()})",
        ),
        labelled(
            "Head", f"{escape(pull_request.head_ref)} @ {escape(pull_request.head_sha)}"
        ),
        *writer_lines(context.participants),
        labelled("Due", escape(run.situation.decision.explanation)),
    ]
    crashed = run.situation.decision.crashed_round
    if crashed is not None:
        done = "would be closed" if run.dry_run else "closed"
        header.append(labelled("Round", f"{crashed.number} {done} as crashed"))
    sections = ["\n".join(header)]
    if run.record is not None:
        sections += [_finding(finding) for finding in run.record.findings]
    sections.append(labelled("Comment", _comment(run)))
    return "\n\n".join(sections) + "\n"


def _finding(finding: ListedFinding) -> str:
    where = finding.path if finding.line is None else f"{finding.path}:{finding.line}"
    lines = [
        f"{escape(where)}  {VERDICT_LABELS[finding.verdict]}",
        TEXT_INDENT + escape(finding.url),
        *[TEXT_INDENT + escape(t) for t in (finding.explanation or "").splitlines()],
        *[TEXT_INDENT + escape(t) for t in (finding.suggestion or "").splitlines()],
    ]
    return "\n".join(lines)


def _comment(run: ListRun) -> str:
    if run.record is None:
        return "not touched"
    said = _state(run.record)
    if run.dry_run:
        return f"would say: {said}   (dry run: nothing is written to the host)"
    return f"{escape(run.comment_url or '')}  {said}"


def _state(record: ListRecord) -> str:
    match record.state:
        case ListState.DONE:
            real = sum(f.verdict is ListVerdict.REAL for f in record.findings)
            return f"{real} of {len(record.findings)} to fix"
        case ListState.FAILED:
            return f"failed: {escape(record.failure or '')}"
        case ListState.STARTED:
            return "started"
