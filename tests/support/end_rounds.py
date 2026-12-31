"""Rounds, records and contexts for the end rule's tests."""

from __future__ import annotations

from dataclasses import replace

from agent_pr_responder.host.port import (
    ChecksState,
    MergeReadiness,
    MergeState,
    PullRequest,
    ReviewThread,
)
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import (
    SCHEMA_VERSION,
    Outcome,
    OutcomeResult,
    Round,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
    Verdict,
)
from tests.support.config_text import repository_config
from tests.support.round_helpers import NOW, open_thread
from tests.support.workspace_setup import REF, pull_request

HEAD_BEFORE = "a" * 40
HEAD_AFTER = "b" * 40
OTHER_HEAD = "c" * 40
THREAD_ID = "PRRT_1"
OPERATOR_LOGIN = "operator"


def outcome(result: OutcomeResult, head: str = HEAD_AFTER) -> Outcome:
    """An outcome; a hand-off carries a reason."""
    reason = "a reason" if result is OutcomeResult.HANDED_TO_PERSON else None
    return Outcome(result=result, head=head, reason=reason, decided_at=NOW)


def finished_round(
    number: int = 1,
    *,
    head_before: str = HEAD_BEFORE,
    head_after: str | None = HEAD_AFTER,
    verdicts: dict[str, Verdict] | None = None,
    state: RoundState = RoundState.FINISHED,
    result: OutcomeResult | None = None,
) -> Round:
    """A round, finished and pushing by default."""
    return Round(
        number=number,
        state=state,
        review_id=f"PRR_{number}",
        review_submitted_at=NOW,
        head_before=head_before,
        head_after=head_after,
        verdicts={} if verdicts is None else verdicts,
        started_at=NOW,
        outcome=None if result is None else outcome(result),
    )


def lookup_of(*rounds: Round) -> RoundRecordLookup:
    """A readable record holding `rounds`."""
    record = RoundRecord(schema_version=SCHEMA_VERSION, rounds=list(rounds))
    return RoundRecordLookup(record, None, 0, None)


def context_of(
    *rounds: Round,
    head: str = HEAD_AFTER,
    is_draft: bool = False,
    round_limit: int | None = None,
) -> RoundContext:
    """A context whose pull request is at `head` and whose record holds `rounds`."""
    request: PullRequest = pull_request(head)
    if is_draft:
        request = replace(request, is_draft=True)
    repository = repository_config(["reviewer"])
    if round_limit is not None:
        repository = repository.model_copy(update={"round_limit": round_limit})
    participants = Participants(REF.host, OPERATOR_LOGIN, OPERATOR_LOGIN)
    return RoundContext(REF, repository, participants, request, lookup_of(*rounds))


def readiness(
    checks: ChecksState | None = ChecksState.SUCCESS,
    merge_state: MergeState = MergeState.CLEAN,
    head: str = HEAD_AFTER,
) -> MergeReadiness:
    """A readiness, passing by default."""
    return MergeReadiness(head, merge_state, checks)


def resolved_thread(thread_id: str = THREAD_ID) -> ReviewThread:
    """A thread that is resolved."""
    thread = open_thread(thread_id)
    return replace(thread, is_resolved=True)
