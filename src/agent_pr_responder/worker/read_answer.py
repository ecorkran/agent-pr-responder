"""Find, parse and validate the worker's answer (design D6)."""

from __future__ import annotations

import re
from collections.abc import Collection, Sequence

from pydantic import BaseModel, ValidationError

from agent_pr_responder.findings import Finding
from agent_pr_responder.round_record import Verdict
from agent_pr_responder.squadron_marker import THREAD_MARKER_PREFIX
from agent_pr_responder.validation_message import describe_validation_error
from agent_pr_responder.worker.answer_reading import AnswerReading
from agent_pr_responder.worker.worker_answer import WorkerAnswer

_FENCED_BLOCK = re.compile(
    r"^[ \t]*(?P<fence>`{3,}|~{3,})[^\n]*\n(?P<body>.*?)^[ \t]*(?P=fence)",
    re.DOTALL | re.MULTILINE,
)


def read_answer(
    message: str, findings: Sequence[Finding], changed: bool
) -> AnswerReading:
    """Return the answer in `message` and the reasons it is not valid; never raise.

    Fenced blocks are tried from the last to the first, whatever their info
    strings, then the text from the first `{` to the last `}`.
    """
    answer, problem = read_document(message, WorkerAnswer)
    if answer is None:
        return AnswerReading(None, (problem,))
    return AnswerReading(answer, tuple(validate_answer(answer, findings, changed)))


def read_document[DocumentT: BaseModel](
    message: str, model: type[DocumentT]
) -> tuple[DocumentT | None, str]:
    """The last document in `message` that fits `model`, or None and why."""
    last_problem = "the message holds no JSON document"
    for candidate in _candidates(message):
        try:
            return model.model_validate_json(candidate), ""
        except ValidationError as error:
            # Carried as the reason when no later candidate validates.
            last_problem = describe_validation_error(error)
    return None, f"no valid answer document: {last_problem}"


def check_thread_ids(
    answered: Collection[str], findings: Sequence[Finding]
) -> list[str]:
    """Return what is missing from an answer, and what does not belong in it."""
    expected = [finding.thread_id for finding in findings]
    missing = [f"no entry for thread {i}" for i in expected if i not in answered]
    unknown = [
        f"entry for {i}, which is not a finding here"
        for i in answered
        if i not in expected
    ]
    return missing + unknown


def validate_answer(
    answer: WorkerAnswer, findings: Sequence[Finding], changed: bool
) -> list[str]:
    """Return every reason the answer does not fit the findings and the change."""
    reasons = check_thread_ids(answer.findings, findings)
    for thread_id, entry in answer.findings.items():
        if not entry.reply.strip():
            reasons.append(f"the reply for {thread_id} is empty")
        # A reply holding a marker, wherever it is, could pass for a Squadron review.
        if THREAD_MARKER_PREFIX in entry.reply:
            reasons.append(
                f"the reply for {thread_id} holds the marker {THREAD_MARKER_PREFIX!r}"
            )
        if entry.verdict is Verdict.FIXED and not changed:
            reasons.append(
                f"{thread_id} is {Verdict.FIXED.value} but the worktree did not change"
            )
    fixed = any(entry.verdict is Verdict.FIXED for entry in answer.findings.values())
    if changed and not fixed:
        reasons.append(f"the worktree changed but no verdict is {Verdict.FIXED.value}")
    return reasons


def _candidates(message: str) -> list[str]:
    blocks = [match["body"] for match in _FENCED_BLOCK.finditer(message)]
    candidates = list(reversed(blocks))
    start, end = message.find("{"), message.rfind("}")
    if start != -1 and end > start:
        candidates.append(message[start : end + 1])
    return candidates
