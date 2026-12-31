"""The answer of a call that only judges, and asking for it (slice 110, D7)."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from pydantic import BaseModel, ConfigDict

from agent_pr_responder.errors import WorkerError
from agent_pr_responder.findings import Finding
from agent_pr_responder.listing.list_prompt import list_prompt, list_retry_prompt
from agent_pr_responder.listing.list_verdict import ListVerdict
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.worker.read_answer import check_thread_ids, read_document


class ListedJudgement(BaseModel):
    """What the worker says about one finding."""

    model_config = ConfigDict(extra="ignore")

    verdict: ListVerdict
    explanation: str
    # What to change; only a real finding needs it.
    suggestion: str | None = None


class ListAnswer(BaseModel):
    """`{"findings": {thread id: {"verdict", "explanation", "suggestion"}}}`."""

    model_config = ConfigDict(extra="ignore")

    findings: dict[str, ListedJudgement]


def ask_for_list(
    call: Callable[[str], str],
    findings: Sequence[Finding],
    instructions: PersonInstructions | None,
) -> ListAnswer:
    """Have the findings judged, asking once more when the answer is not valid.

    `call` gives a prompt to the worker and returns its final message.

    Raises:
        WorkerError: the answer was not valid twice.
        The errors of `call`.
    """
    message = call(list_prompt(findings, instructions))
    answer, reasons = _read(message, findings)
    if answer is None or reasons:
        message = call(list_retry_prompt(findings, instructions, message, reasons))
        answer, reasons = _read(message, findings)
    if answer is None or reasons:
        raise WorkerError(
            "the worker's answer was not valid twice: " + "; ".join(reasons)
        )
    return answer


def _read(
    message: str, findings: Sequence[Finding]
) -> tuple[ListAnswer | None, list[str]]:
    """The answer in `message`, or None, and every reason it is not valid."""
    answer, problem = read_document(message, ListAnswer)
    if answer is None:
        return None, [problem]
    reasons = check_thread_ids(answer.findings, findings)
    for thread_id, entry in answer.findings.items():
        if not entry.explanation.strip():
            reasons.append(f"the explanation for {thread_id} is empty")
        if entry.verdict is ListVerdict.REAL and not (entry.suggestion or "").strip():
            reasons.append(
                f"{thread_id} is {entry.verdict.value} and has no suggestion"
            )
    return answer, reasons
