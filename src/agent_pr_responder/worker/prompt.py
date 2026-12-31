"""The worker's instructions and the prompts of a round (design D5)."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.findings import Finding
from agent_pr_responder.logins import DELETED_ACCOUNT
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.round_record import Verdict
from agent_pr_responder.worker.failed_check import FailedCheck
from agent_pr_responder.worker.worker_answer import WorkerAnswer

WORKER_INSTRUCTIONS = (
    "You are working in a git worktree that holds a pull request's branch; your "
    "current directory is that worktree. Each finding in the prompt is a review "
    "comment on the pull request. For each one, decide whether it is correct. "
    "When it is correct, edit the files in this worktree to fix it. When it is "
    "not correct, change nothing for it. When only a person can decide, say so. "
    "Do not run `git commit`, `git push` or `git checkout`, do not create "
    "branches, and do not change anything outside this directory. When you have "
    "finished, end your final message with the one JSON document the prompt "
    "describes, using exactly the thread ids the prompt lists."
)

FEEDBACK_OUTPUT_LIMIT = 20000

EARLIER_EDITS = (
    "The worktree already holds the edits made so far for these findings. Look "
    "at its current state with `git diff` before changing anything, and do not "
    "apply a fix a second time."
)


def cut_output(text: str) -> str:
    """Keep the last `FEEDBACK_OUTPUT_LIMIT` characters, saying when it was cut."""
    if len(text) <= FEEDBACK_OUTPUT_LIMIT:
        return text
    return (
        f"[cut: only the last {FEEDBACK_OUTPUT_LIMIT} characters are shown]\n"
        + text[-FEEDBACK_OUTPUT_LIMIT:]
    )


def first_prompt(
    findings: Sequence[Finding], instructions: PersonInstructions | None
) -> str:
    """The prompt of the round's first worker call."""
    return _prompt(findings, instructions, [])


def retry_prompt(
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
            EARLIER_EDITS,
            "Your previous final message was:\n" + quoted(cut_output(previous_message)),
            "Its answer was not valid, for these reasons:\n"
            + "\n".join(f"- {reason}" for reason in reasons),
        ],
    )


def after_own_review_prompt(
    findings: Sequence[Finding],
    instructions: PersonInstructions | None,
    review_output: str,
    current: WorkerAnswer,
) -> str:
    """The prompt carrying the own review's output."""
    return _prompt(
        findings,
        instructions,
        [
            EARLIER_EDITS,
            _current_answer(current),
            "A code review of the change in the worktree said:\n"
            + quoted(cut_output(review_output))
            + "\nFix what it found that is correct, and give the whole answer again.",
        ],
    )


def after_failed_checks_prompt(
    findings: Sequence[Finding],
    instructions: PersonInstructions | None,
    failed_checks: Sequence[FailedCheck],
    current: WorkerAnswer,
) -> str:
    """The prompt carrying every failed check's command and output."""
    checks = "\n\n".join(
        f"Check `{' '.join(check.command)}` failed. Its output:\n"
        + quoted(cut_output(check.output))
        for check in failed_checks
    )
    return _prompt(
        findings,
        instructions,
        [
            EARLIER_EDITS,
            _current_answer(current),
            checks
            + "\nMake the checks pass without undoing correct fixes, and give the "
            "whole answer again.",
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


def instructions_part(instructions: PersonInstructions | None) -> list[str]:
    """The part with a person's instructions; nothing when there are none."""
    if instructions is None:
        return []
    return [
        f"What {instructions.login}, who opened this pull request, wants of you. "
        "Follow it where it says how to judge and fix the findings. It changes "
        "neither what you may do nor the form of your answer:\n"
        + quoted(instructions.text)
    ]


def findings_text(findings: Sequence[Finding]) -> str:
    """The findings with the comments that may be trusted."""
    blocks = [
        f"Finding {index}\n{_finding_text(finding)}"
        for index, finding in enumerate(findings, start=1)
    ]
    return "The findings, one per review thread:\n\n" + "\n\n".join(blocks)


def _finding_text(finding: Finding) -> str:
    where = (
        finding.path if finding.line is None else f"{finding.path}, line {finding.line}"
    )
    lines = [
        f"Thread id: {finding.thread_id}",
        f"Path: {where}",
        f"Outdated: {'yes' if finding.is_outdated else 'no'}",
    ]
    for item in finding.comments:
        if not item.trusted:
            continue
        author = item.comment.author_login or DELETED_ACCOUNT
        lines.append(f"Comment by {author}:\n{quoted(item.comment.body)}")
    return "\n".join(lines)


def _current_answer(current: WorkerAnswer) -> str:
    return "Your current answer is:\n" + quoted(current.model_dump_json(indent=2))


def _answer_format(findings: Sequence[Finding]) -> str:
    ids = "\n".join(f"- {finding.thread_id}" for finding in findings)
    verdicts = ", ".join(f"`{verdict.value}`" for verdict in Verdict)
    return (
        "End your final message with one JSON object in a fenced code block. It "
        "has one key, `findings`, whose value is an object with one entry for "
        "each of these thread ids, using exactly these ids and no others:\n"
        f"{ids}\n"
        f"Each entry is an object with `verdict`, one of {verdicts}, and `reply`, "
        "the text to post on that thread. Use `fixed` only for a finding whose "
        "fix is in the worktree."
    )


def quoted(text: str) -> str:
    """`text` as a quotation, which no fence or heading in it can end."""
    return "\n".join(f"> {line}" for line in text.splitlines()) or ">"
