"""What the end rule decides for a pull request (slice 104 design, D2)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum

from agent_pr_responder.host.port import (
    ChecksState,
    MergeReadiness,
    MergeState,
    ReviewThread,
)
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import Round

# The merge states that mean nothing is left for a person to clear.
PASSING_MERGE_STATES = frozenset({MergeState.CLEAN, MergeState.HAS_HOOKS})
WAITING_CHECKS = frozenset({ChecksState.PENDING, ChecksState.EXPECTED})
FAILED_CHECKS = frozenset({ChecksState.FAILURE, ChecksState.ERROR})

DRAFT_REASON = "the pull request is a draft"
MERGE_STATE_UNCOMPUTED_REASON = "the host has not computed the merge state yet"
NO_CHECK_STATE_REASON = "the head has no check state"
PASS_REASON = "the checks passed and the merge state is clean"


class EndKind(StrEnum):
    """What the end rule does."""

    WAIT = "wait"
    PASS = "pass"
    HAND_OFF = "hand_off"


@dataclass(frozen=True)
class EndDecision:
    """The end rule's decision and the reason for it."""

    kind: EndKind
    reason: str


def head_moved_reason(judged: str, found: str) -> str:
    """Row 1: the pull request is not at the head the last round left."""
    return (
        f"someone pushed after the last round: it left {judged}, "
        f"the pull request is at {found}"
    )


def checks_head_reason(read_for: str, found: str) -> str:
    """Row 1: the check state belongs to another commit than the head."""
    return (
        f"the check state was read for {read_for}, but the pull request is at {found}"
    )


def unresolved_reason(count: int) -> str:
    """Row 2: threads a round answered are still unresolved."""
    noun = (
        "thread a round answered is" if count == 1 else "threads a round answered are"
    )
    return f"{count} {noun} unresolved"


def waiting_checks_reason(checks: ChecksState) -> str:
    """Row 4: the checks have not finished."""
    return f"the host's checks are {checks.value.lower()}"


def failed_checks_reason(checks: ChecksState) -> str:
    """Row 6: the checks failed."""
    return f"the host's checks failed ({checks.value.lower()})"


def merge_state_reason(state: MergeState) -> str:
    """Row 7: the host does not call the pull request mergeable."""
    return f"merge state {state.value}"


def answered_threads(
    rounds: Sequence[Round], threads: Sequence[ReviewThread]
) -> list[ReviewThread]:
    """The threads that have a verdict in any round.

    A verdict's thread the pull request no longer has is skipped.
    """
    answered = {thread_id for round_ in rounds for thread_id in round_.verdicts}
    return [thread for thread in threads if thread.id in answered]


def decide_end(
    context: RoundContext,
    last_round: Round,
    threads: Sequence[ReviewThread],
    readiness: MergeReadiness,
) -> EndDecision:
    """Apply D2's table; the first row that holds decides. Raises nothing."""
    pull_request = context.pull_request
    judged = last_round.head_after or last_round.head_before
    if pull_request.head_sha != judged:
        return _hand_off(head_moved_reason(judged, pull_request.head_sha))
    if readiness.head_sha != pull_request.head_sha:
        return _hand_off(checks_head_reason(readiness.head_sha, pull_request.head_sha))
    rounds = (
        []
        if context.round_record.record is None
        else context.round_record.record.rounds
    )
    unresolved = [t for t in answered_threads(rounds, threads) if not t.is_resolved]
    if unresolved:
        return _hand_off(unresolved_reason(len(unresolved)))
    if pull_request.is_draft or readiness.merge_state is MergeState.DRAFT:
        return _hand_off(DRAFT_REASON)
    return _decide_on_checks(readiness)


def _decide_on_checks(readiness: MergeReadiness) -> EndDecision:
    """Rows 4 to 8: the check state, then the merge state."""
    checks = readiness.checks
    if checks is not None and checks in WAITING_CHECKS:
        return EndDecision(EndKind.WAIT, waiting_checks_reason(checks))
    if readiness.merge_state is MergeState.UNKNOWN:
        return EndDecision(EndKind.WAIT, MERGE_STATE_UNCOMPUTED_REASON)
    if checks is None:
        return _hand_off(NO_CHECK_STATE_REASON)
    if checks in FAILED_CHECKS:
        return _hand_off(failed_checks_reason(checks))
    if readiness.merge_state not in PASSING_MERGE_STATES:
        return _hand_off(merge_state_reason(readiness.merge_state))
    return EndDecision(EndKind.PASS, PASS_REASON)


def _hand_off(reason: str) -> EndDecision:
    return EndDecision(EndKind.HAND_OFF, reason)
