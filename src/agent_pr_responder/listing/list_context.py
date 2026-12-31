"""What is read of a pull request before its findings are judged (slice 110, D3)."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime

from agent_pr_responder.errors import FindingError, RoundRefusedError
from agent_pr_responder.findings import (
    Finding,
    select_findings,
    unanswered_findings,
)
from agent_pr_responder.host.port import (
    HostPort,
    PullRequest,
    PullRequestComment,
    SubmittedReview,
)
from agent_pr_responder.listing.decide_list import (
    ListDecision,
    decide_list,
    is_review_due,
)
from agent_pr_responder.listing.list_comment import ListComment, find_list_comment
from agent_pr_responder.participants import Participants
from agent_pr_responder.review_state import read_settings
from agent_pr_responder.round import answered_review
from agent_pr_responder.round_record import (
    RoundRecordLookup,
    find_owner_record,
    find_round_record,
)
from agent_pr_responder.settings_source import ListSettings, SettingsSource
from agent_pr_responder.target import PullRequestRef


@dataclass(frozen=True)
class ListContext:
    """The pull request, who takes part, its settings and its list comment."""

    ref: PullRequestRef
    participants: Participants
    pull_request: PullRequest
    settings: ListSettings
    round_record: RoundRecordLookup
    list_comment: ListComment | None
    # The round record of the owner's own instance.
    owner_record: PullRequestComment | None


@dataclass(frozen=True)
class ListSituation:
    """A context with the review to judge, its findings and what to do."""

    context: ListContext
    review: SubmittedReview | None
    # None when no review is due, and an error when a thread cannot be used.
    findings: tuple[Finding, ...] | FindingError | None
    decision: ListDecision


def read_list_situation(
    url: str,
    settings: SettingsSource,
    host: HostPort,
    now: Callable[[], datetime],
    *,
    asked: bool,
) -> ListSituation:
    """Read what the decision needs, and decide. The threads only for a due review.

    With `asked`, a person wants the latest review judged, again if it was.

    Raises:
        The errors of `read_settings` and of the reads.
        RoundRefusedError: the author's findings are not listed any more.
        RoundRecordError: the list comment cannot be read.
    """
    ref, pull_request, found = read_settings(url, settings, host)
    if not isinstance(found.settings, ListSettings):
        raise RoundRefusedError(f"{url}: its findings are not to be listed any more")
    comments = host.read_comments(ref)
    participants = found.participants
    context = ListContext(
        ref=ref,
        participants=participants,
        pull_request=pull_request,
        settings=found.settings,
        round_record=find_round_record(comments, participants),
        list_comment=find_list_comment(comments, participants),
        owner_record=find_owner_record(comments, participants),
    )
    reviewers = found.settings.reviewers
    review = answered_review(host.read_reviews(ref), reviewers, participants, ref)
    record = None if context.list_comment is None else context.list_comment.record
    findings: tuple[Finding, ...] | FindingError | None = None
    if is_review_due(record, review, asked=asked):
        threads = host.read_review_threads(ref)
        try:
            selection = select_findings(threads, reviewers, participants, ref)
            findings = tuple(unanswered_findings(selection))
        except FindingError as error:
            # Kept, not raised: the next poll would meet the same thread, so it
            # is written into the comment as this review's result.
            findings = error
    decision = decide_list(
        pull_request,
        participants,
        context.round_record,
        record,
        review,
        findings,
        found.settings.crashed_run_age_seconds,
        now(),
    )
    return ListSituation(context, review, findings, decision)
