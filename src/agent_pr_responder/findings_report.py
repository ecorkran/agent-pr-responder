"""The text `findings` prints."""

from __future__ import annotations

from collections import Counter

from agent_pr_responder.findings import Finding, FindingComment
from agent_pr_responder.logins import login_in
from agent_pr_responder.review_state import ReviewState
from agent_pr_responder.round_record import Round, RoundRecordLookup, Verdict
from agent_pr_responder.terminal_escape import escape_control_characters as escape
from agent_pr_responder.utc_time import format_utc

DELETED_USER = "(deleted user)"
LABEL_WIDTH = 14
COMMENT_INDENT = "    "
BODY_INDENT = "        "
MARK_OUTDATED = "[outdated]"
MARK_ANSWERED = "[answered by the operator]"
MARK_UNTRUSTED = "[not given to the worker]"
MARK_SQUADRON = "[squadron]"
NO_VALUE = "-"
NO_REVIEWERS = "nobody"


def render_findings_report(state: ReviewState) -> str:
    """Return the whole report `findings` prints for `state`."""
    sections = [
        _header(state),
        _summary(state),
        *(
            _finding(number, finding)
            for number, finding in enumerate(state.selection.findings, start=1)
        ),
    ]
    return "\n\n".join(sections) + "\n"


def _header(state: ReviewState) -> str:
    """The pull request, operator and round-record lines."""
    context = state.context
    pull_request, operator = context.pull_request, context.operator
    author = _login(pull_request.author_login)
    if not login_in(pull_request.author_login, [operator.login]):
        author += "  (not the operator)"
    lines = [
        _labelled(
            "Pull request",
            f"{escape(pull_request.url)}  ({pull_request.state.lower()})",
        ),
        _labelled("Title", escape(pull_request.title)),
        _labelled("Author", author),
        _labelled(
            "Head",
            f"{escape(pull_request.head_ref)} @ {escape(pull_request.head_sha)}",
        ),
        _labelled(
            "Operator",
            f"{escape(operator.login)} on {escape(operator.host)}",
        ),
        *_round_record_lines(context.round_record),
    ]
    ignored = context.round_record.ignored_count
    if ignored:
        noun = "comment" if ignored == 1 else "comments"
        lines.append(
            _labelled("Ignored", f"{ignored} round-record {noun} by another author")
        )
    return "\n".join(lines)


def _round_record_lines(lookup: RoundRecordLookup) -> list[str]:
    """`Round record` followed by one line per round, `none`, or the error."""
    if lookup.error is not None:
        return [_labelled("Round record", f"error: {escape(str(lookup.error))}")]
    if lookup.record is None or not lookup.record.rounds:
        return [_labelled("Round record", "none")]
    rounds = [_round_line(round_) for round_ in lookup.record.rounds]
    return [_labelled("Round record", rounds[0])] + [
        " " * LABEL_WIDTH + line for line in rounds[1:]
    ]


def _round_line(round_: Round) -> str:
    """Number, state, review id, heads, verdict counts and reason of a round."""
    counts = Counter(round_.verdicts.values())
    verdicts = ", ".join(f"{verdict} {counts[verdict]}" for verdict in Verdict)
    review = escape(round_.review_id or NO_VALUE)
    head_after = escape(round_.head_after or NO_VALUE)
    line = (
        f"round {round_.number}  {round_.state}  review {review}"
        f"  head {escape(round_.head_before)} -> {head_after}  {verdicts}"
    )
    if round_.reason is not None:
        line += f"  reason: {escape(round_.reason)}"
    return line


def _summary(state: ReviewState) -> str:
    """The `Findings` line and, when threads were left out, the `Left out` line."""
    allowed = state.context.repository.reviewers
    reviewers = ", ".join(escape(login) for login in allowed) or NO_REVIEWERS
    count = len(state.selection.findings)
    operator = escape(state.context.operator.login)
    lines = [
        f"Findings: {count}   (unresolved threads started by: {reviewers}; "
        f"Squadron threads by {operator})"
    ]
    excluded = state.selection.excluded
    if excluded:
        authors = dict.fromkeys(_login(t.comments[0].author_login) for t in excluded)
        noun = "thread" if len(excluded) == 1 else "threads"
        lines.append(
            f"Left out: {len(excluded)} unresolved {noun} started by: "
            + ", ".join(authors)
        )
    return "\n".join(lines)


def _finding(number: int, finding: Finding) -> str:
    """One finding with every comment in full."""
    location = escape(finding.path)
    if finding.line is not None:
        location += f":{finding.line}"
    marks = [
        *[MARK_SQUADRON] * finding.from_squadron,
        *[MARK_OUTDATED] * finding.is_outdated,
        *[MARK_ANSWERED] * finding.answered,
    ]
    heading = "  ".join([f"[{number}] {escape(finding.thread_id)}", location, *marks])
    lines = [heading, COMMENT_INDENT + escape(finding.url)]
    for item in finding.comments:
        lines += _comment_lines(item)
    return "\n".join(lines)


def _comment_lines(item: FindingComment) -> list[str]:
    """A comment's heading and its indented body."""
    comment = item.comment
    when = format_utc(comment.created_at)
    heading = f"{COMMENT_INDENT}{_login(comment.author_login)}  {when}"
    if not item.trusted:
        heading += f"  {MARK_UNTRUSTED}"
    body = escape(comment.body).split("\n")
    return [heading, *(BODY_INDENT + line if line else "" for line in body)]


def _labelled(label: str, value: str) -> str:
    """A header line with its label padded to the label column."""
    return f"{label:<{LABEL_WIDTH}}{value}"


def _login(login: str | None) -> str:
    """An escaped login, or `(deleted user)`."""
    return DELETED_USER if login is None else escape(login)
