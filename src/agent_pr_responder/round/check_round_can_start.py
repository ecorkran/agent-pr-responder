"""Whether a round may start, and which round crashed (design D3)."""

from __future__ import annotations

from datetime import datetime, timedelta

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.host.port import (
    PullRequest,
    PullRequestState,
    RepositoryPermission,
)
from agent_pr_responder.logins import DELETED_ACCOUNT
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_record import Round, RoundRecordLookup, RoundState

CRASHED_ROUND_REASON = (
    "the run that started this round did not finish; its threads may be unanswered"
)

PUSH_PERMISSIONS = frozenset(
    {
        RepositoryPermission.ADMIN,
        RepositoryPermission.MAINTAIN,
        RepositoryPermission.WRITE,
    }
)


def check_round_can_start(
    repository: RepositoryConfig,
    participants: Participants,
    pull_request: PullRequest,
    round_record: RoundRecordLookup,
    now: datetime,
) -> Round | None:
    """Raise for the first reason a round may not start on the pull request.

    A crashed round is one recorded as started for longer than the configured
    age. It is returned, to be closed, before the pull request and the limit are
    looked at. None means a new round may start.

    Raises:
        RoundRefusedError: naming the cause.
    """
    url = pull_request.url
    check_record_readable(url, round_record)
    rounds = [] if round_record.record is None else round_record.record.rounds
    started = None
    if rounds and rounds[-1].state is RoundState.STARTED:
        started = rounds[-1]
    age_limit = timedelta(seconds=repository.crashed_round_age_seconds)
    if started is not None and now - started.started_at > age_limit:
        return started
    check_pull_request(participants, pull_request)
    if started is not None:
        raise RoundRefusedError(
            f"round {started.number} of {url} is still recorded as started; it counts "
            f"as crashed once it is older than {repository.crashed_round_age_seconds} "
            "seconds (crashed_round_age_seconds)"
        )
    if len(rounds) >= repository.round_limit:
        raise RoundRefusedError(
            f"{url} has had {len(rounds)} rounds; the limit is {repository.round_limit}"
        )
    return None


def check_record_readable(url: str, round_record: RoundRecordLookup) -> None:
    """Refuse a round record that cannot be read."""
    if round_record.error is not None:
        raise RoundRefusedError(
            f"the round record of {url} cannot be read: {round_record.error}"
        )


def check_pull_request(participants: Participants, pull_request: PullRequest) -> None:
    """Refuse a pull request that is not open, not the owner's, or not pushable.

    An app is not told its permission. GitHub refuses it the token instead.
    """
    url = pull_request.url
    if pull_request.state is not PullRequestState.OPEN:
        raise RoundRefusedError(
            f"{url} is {pull_request.state.value.lower()}, not open"
        )
    if not participants.is_owner(pull_request):
        author = pull_request.author_login or DELETED_ACCOUNT
        owner = participants.owner or DELETED_ACCOUNT
        raise RoundRefusedError(
            f"{url} was opened by {author}, not by the operator {owner}"
        )
    if pull_request.is_cross_repository:
        raise RoundRefusedError(f"{url} comes from a fork; forks are not supported")
    if participants.writer_is_app:
        return
    if pull_request.viewer_permission not in PUSH_PERMISSIONS:
        permission = pull_request.viewer_permission
        held = (
            "no permission" if permission is None else f"{permission.value} permission"
        )
        raise RoundRefusedError(
            f"{participants.writer} has {held} on the repository of {url}; "
            "ADMIN, MAINTAIN or WRITE is needed to push"
        )
