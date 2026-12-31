"""What the `list` mode does with a pull request (slice 110 design, D7). No I/O."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import StrEnum

from agent_pr_responder.errors import FindingError
from agent_pr_responder.findings import Finding
from agent_pr_responder.host.port import PullRequest, SubmittedReview
from agent_pr_responder.listing.list_record import ListRecord, ListState
from agent_pr_responder.logins import DELETED_ACCOUNT
from agent_pr_responder.participants import Participants
from agent_pr_responder.round import (
    check_pull_request,
    check_record_readable,
    last_round,
)
from agent_pr_responder.round_record import Round, RoundRecordLookup, RoundState
from agent_pr_responder.utc_time import format_utc


class ListStep(StrEnum):
    """What is written, if anything."""

    # Nothing, apart from a crashed round that is closed.
    IDLE = "idle"
    # That the run which began the judging did not finish.
    CLOSE = "close"
    # That nothing is left to answer.
    CLEAR = "clear"
    # The findings, once a model has judged them.
    JUDGE = "judge"


@dataclass(frozen=True)
class ListDecision:
    """The step, why, and a crashed round to close before it."""

    step: ListStep
    explanation: str
    crashed_round: Round | None = None

    @property
    def acts(self) -> bool:
        """Whether anything is written."""
        return self.step is not ListStep.IDLE or self.crashed_round is not None


def is_review_due(
    record: ListRecord | None, review: SubmittedReview | None, *, asked: bool
) -> bool:
    """Whether the latest review is another than the one the comment names."""
    if review is None:
        return False
    return asked or record is None or record.review_id != review.id


def decide_list(
    pull_request: PullRequest,
    participants: Participants,
    round_record: RoundRecordLookup,
    record: ListRecord | None,
    review: SubmittedReview | None,
    findings: Sequence[Finding] | FindingError | None,
    crashed_age_seconds: int,
    now: datetime,
) -> ListDecision:
    """Decide from what was read. `findings` is None when no review is due.

    Raises:
        RoundRefusedError: the pull request is not open or comes from a fork, or
            its round record cannot be read.
    """
    check_record_readable(pull_request.url, round_record)
    check_pull_request(participants, pull_request)
    age = timedelta(seconds=crashed_age_seconds)
    crashed: Round | None = None
    last = last_round(round_record)
    if last is not None and last.state is RoundState.STARTED:
        if now - last.started_at <= age:
            # The author chose `list` while a round ran, or before it was closed.
            return ListDecision(
                ListStep.IDLE,
                f"round {last.number} is still recorded as started; it counts as "
                f"crashed once it is older than {crashed_age_seconds} seconds",
            )
        crashed = last
    if findings is not None and review is not None:
        author = review.author_login or DELETED_ACCOUNT
        named = f"review {review.id} by {author}"
        if isinstance(findings, FindingError) or findings:
            submitted = format_utc(review.submitted_at)
            why = f"{named}, submitted {submitted}"
            return ListDecision(ListStep.JUDGE, why, crashed)
        step = ListStep.IDLE if record is None else ListStep.CLEAR
        return ListDecision(step, f"{named} left nothing to answer", crashed)
    if record is not None and record.state is ListState.STARTED:
        if now - record.started_at > age:
            why = f"the judging of review {record.review_id} did not finish"
            return ListDecision(ListStep.CLOSE, why, crashed)
        why = f"review {record.review_id} is recorded as being judged"
        return ListDecision(ListStep.IDLE, why, crashed)
    if review is None:
        return ListDecision(ListStep.IDLE, "no review is due", crashed)
    why = f"no review is due; the list comment names review {review.id}"
    return ListDecision(ListStep.IDLE, why, crashed)
