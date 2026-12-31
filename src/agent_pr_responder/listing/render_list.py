"""Write the list comment (slice 110 design, D7). No I/O."""

from __future__ import annotations

import re
from collections.abc import Iterator, Sequence

from agent_pr_responder.comment_marker import DETAILS_TAG
from agent_pr_responder.listing.list_record import ListedFinding, ListRecord, ListState
from agent_pr_responder.listing.list_verdict import ListVerdict

LIST_MARKER = "<!-- agent-pr-responder:list -->"
JSON_FENCE = "```json"
# GitHub's limit for a comment.
MAX_COMMENT_CHARACTERS = 65_536
NO_ROOM = "(left out: the comment has no room for it)"

_CODE_SPAN = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)")
# What the comment itself is built of: never repeated, also not as code.
_STRUCTURE = re.compile(r"<!--|</?(?:details|summary)", re.IGNORECASE)
_MENTION = re.compile(r"@(?=\w)")
# Not visible, and enough that GitHub notifies nobody.
_WORD_JOINER = "\u2060"
# Which explanations are given up first when there is no room.
_LEAST_NEEDED_FIRST = (
    ListVerdict.NOT_REAL,
    ListVerdict.NEEDS_PERSON,
    ListVerdict.REAL,
)


def render_list(record: ListRecord) -> str:
    """The whole comment body, shortened until a comment can hold it."""
    body = ""
    for shorter in _shorter_and_shorter(record):
        body = _render(shorter)
        if _length(body) <= MAX_COMMENT_CHARACTERS:
            break
    return body


def _shorter_and_shorter(record: ListRecord) -> Iterator[ListRecord]:
    """The record, then without explanations one by one, then without findings."""
    yield record
    findings = list(record.findings)
    order = [
        index
        for verdict in _LEAST_NEEDED_FIRST
        for index in reversed(range(len(findings)))
        if findings[index].verdict is verdict
    ]
    for index in order:
        findings[index] = findings[index].model_copy(
            update={"explanation": None, "suggestion": None}
        )
        yield record.model_copy(update={"findings": tuple(findings)})
    for count in range(1, len(order) + 1):
        gone = set(order[:count])
        kept = tuple(f for index, f in enumerate(findings) if index not in gone)
        yield record.model_copy(update={"findings": kept, "left_out": count})


def _length(text: str) -> int:
    """The characters as GitHub may count them: two for one beyond the base plane."""
    return len(text.encode("utf-16-le")) // 2


def _render(record: ListRecord) -> str:
    # `<` can begin a tag or a marker, so the JSON holds it escaped.
    data = record.model_dump_json().replace("<", "\\u003c")
    return "\n".join(
        [
            LIST_MARKER,
            "",
            *_summary(record),
            "",
            DETAILS_TAG,
            "<summary>For programs</summary>",
            "",
            JSON_FENCE,
            data,
            "```",
            "",
            "</details>",
            "",
        ]
    )


def _summary(record: ListRecord) -> list[str]:
    if record.review_id is None:
        return ["No review has been judged yet."]
    about = f"the review `{record.review_id}` at `{record.head}`"
    if record.state is ListState.STARTED:
        return [f"Judging the findings of {about}."]
    if record.state is ListState.FAILED:
        return [
            f"The findings of {about} could not be judged: "
            f"{_inline(record.failure or '')}"
        ]
    if not record.findings and not record.left_out:
        return [f"Nothing is left to answer, as of {about}."]
    by_verdict = {
        verdict: [f for f in record.findings if f.verdict is verdict]
        for verdict in ListVerdict
    }
    real = by_verdict[ListVerdict.REAL]
    waiting = by_verdict[ListVerdict.NEEDS_PERSON]
    dropped = by_verdict[ListVerdict.NOT_REAL]
    lines = [f"The findings of {about}. Nothing was changed or answered.", ""]
    lines += [f"### To fix ({len(real)})", "", *(_items(real, "- [ ]") or ["None."])]
    if waiting:
        lines += ["", f"### For a person to decide ({len(waiting)})", ""]
        lines += _items(waiting, "-")
    if dropped:
        lines += ["", DETAILS_TAG, f"<summary>Dropped ({len(dropped)})</summary>", ""]
        lines += [*_items(dropped, "-"), "", "</details>"]
    if record.left_out:
        lines += ["", f"{record.left_out} more had no room here."]
    return lines


def _items(findings: Sequence[ListedFinding], bullet: str) -> list[str]:
    """Each finding as an item, with what was said of it on lines of their own."""
    lines: list[str] = []
    for finding in findings:
        where = (
            finding.path if finding.line is None else f"{finding.path}:{finding.line}"
        )
        # A path is shown as code, where only a backtick could end it.
        lines.append(f"{bullet} [`{_one_line(where).replace('`', '')}`]({finding.url})")
        if finding.explanation is None:
            lines.append(f"  - Why: {NO_ROOM}")
            continue
        lines.append(f"  - Why: {_inline(finding.explanation)}")
        if finding.suggestion:
            lines.append(f"  - Change: {_inline(finding.suggestion)}")
    return lines


def _one_line(text: str) -> str:
    return " ".join(text.split())


def _inline(text: str) -> str:
    """Text a model or a program wrote, which can change nothing around it.

    It stays on one line that begins with other words, so no fence, heading or
    marker begins in it. Outside code, a tag is shown and not read, and a
    mention notifies nobody.
    """
    line = _one_line(text)
    parts: list[str] = []
    position = 0
    for span in _CODE_SPAN.finditer(line):
        code = span.group()
        parts += [
            _plain(line[position : span.start()]),
            _plain(code) if _STRUCTURE.search(code) else code,
        ]
        position = span.end()
    return "".join([*parts, _plain(line[position:])])


def _plain(text: str) -> str:
    return _MENTION.sub(f"@{_WORD_JOINER}", text.replace("<", "&lt;"))
