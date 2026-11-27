"""The refusals checked before a round starts (design D2)."""

from __future__ import annotations

from review_agent.config import RepositoryConfig
from review_agent.errors import RoundRefusedError
from review_agent.host.port import (
    Operator,
    PullRequest,
    PullRequestState,
    RepositoryPermission,
)
from review_agent.logins import login_in
from review_agent.round_record import RoundRecordLookup, RoundState

PUSH_PERMISSIONS = frozenset(
    {
        RepositoryPermission.ADMIN,
        RepositoryPermission.MAINTAIN,
        RepositoryPermission.WRITE,
    }
)


def check_round_can_start(
    repository: RepositoryConfig,
    operator: Operator,
    pull_request: PullRequest,
    round_record: RoundRecordLookup,
) -> None:
    """Raise for the first reason a round may not start on the pull request.

    Raises:
        RoundRefusedError: naming the cause.
    """
    url = pull_request.url
    if pull_request.state is not PullRequestState.OPEN:
        raise RoundRefusedError(
            f"{url} is {pull_request.state.value.lower()}, not open"
        )
    if not login_in(pull_request.author_login, [operator.login]):
        author = pull_request.author_login or "a deleted account"
        raise RoundRefusedError(
            f"{url} was opened by {author}, not by the operator {operator.login}"
        )
    if pull_request.is_cross_repository:
        raise RoundRefusedError(f"{url} comes from a fork; forks are not supported")
    if pull_request.viewer_permission not in PUSH_PERMISSIONS:
        permission = pull_request.viewer_permission
        held = (
            "no permission" if permission is None else f"{permission.value} permission"
        )
        raise RoundRefusedError(
            f"{operator.login} has {held} on the repository of {url}; "
            "ADMIN, MAINTAIN or WRITE is needed to push"
        )
    if round_record.error is not None:
        raise RoundRefusedError(
            f"the round record of {url} cannot be read: {round_record.error}"
        )
    rounds = [] if round_record.record is None else round_record.record.rounds
    if rounds and rounds[-1].state is RoundState.STARTED:
        raise RoundRefusedError(
            f"round {rounds[-1].number} of {url} is still recorded as started"
        )
    if len(rounds) >= repository.round_limit:
        raise RoundRefusedError(
            f"{url} has had {len(rounds)} rounds; the limit is {repository.round_limit}"
        )
