"""The message of a round's commit (design D5)."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.findings import Finding
from agent_pr_responder.round_record import Verdict
from agent_pr_responder.worker import WorkerAnswer

COMMIT_MESSAGE_TEMPLATE = (
    "fix: address review findings (agent-pr-responder round {number})\n\n{urls}"
)


def commit_message(
    number: int, findings: Sequence[Finding], answer: WorkerAnswer
) -> str:
    """The subject, then the URL of each finding the answer calls fixed."""
    urls = [
        finding.url
        for finding in findings
        if answer.findings[finding.thread_id].verdict is Verdict.FIXED
    ]
    return COMMIT_MESSAGE_TEMPLATE.format(number=number, urls="\n".join(urls)).rstrip()
