"""The instructions and prompts of a call that only judges (slice 110, D7)."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.findings import Finding
from agent_pr_responder.listing.list_verdict import ListVerdict
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.worker.prompt import (
    cut_output,
    findings_text,
    instructions_part,
    quoted,
)

LIST_INSTRUCTIONS = (
    "You are looking at a git worktree that holds a pull request's branch; your "
    "current directory is that worktree. Each finding in the prompt is a review "
    "comment on the pull request. For each one, read the code it is about and "
    "decide whether it is correct. You cannot change anything and have no shell: "
    "somebody else fixes what you confirm, so say exactly what is wrong and what "
    "to change. When only a person can decide, say so. When you have finished, "
    "end your final message with the one JSON document the prompt describes, "
    "using exactly the thread ids the prompt lists."
)


def list_prompt(
    findings: Sequence[Finding], instructions: PersonInstructions | None
) -> str:
    """The prompt of the first call."""
    return _prompt(findings, instructions, [])


def list_retry_prompt(
    findings: Sequence[Finding],
    instructions: PersonInstructions | None,
    previous_message: str,
    reasons: Sequence[str],
) -> str:
    """The prompt after an answer that was not valid."""
    return _prompt(
        findings,
        instructions,
        [
            "Your previous final message was:\n" + quoted(cut_output(previous_message)),
            "Its answer was not valid, for these reasons:\n"
            + "\n".join(f"- {reason}" for reason in reasons),
        ],
    )


def _prompt(
    findings: Sequence[Finding],
    instructions: PersonInstructions | None,
    middle: Sequence[str],
) -> str:
    parts = [
        *instructions_part(instructions),
        findings_text(findings),
        *middle,
        _answer_format(findings),
    ]
    return "\n\n".join(parts) + "\n"


def _answer_format(findings: Sequence[Finding]) -> str:
    ids = "\n".join(f"- {finding.thread_id}" for finding in findings)
    verdicts = ", ".join(f"`{verdict.value}`" for verdict in ListVerdict)
    return (
        "End your final message with one JSON object in a fenced code block. It "
        "has one key, `findings`, whose value is an object with one entry for "
        "each of these thread ids, using exactly these ids and no others:\n"
        f"{ids}\n"
        f"Each entry is an object with `verdict`, one of {verdicts}, and "
        "`explanation`, one to three sentences saying why. An entry whose verdict "
        f"is `{ListVerdict.REAL.value}` also has `suggestion`, what to change."
    )
