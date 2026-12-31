"""Whether the end rule applies to a pull request (slice 104 design, D1)."""

from __future__ import annotations

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.host.port import PullRequest
from agent_pr_responder.participants import Participants
from agent_pr_responder.round import (
    check_pull_request,
    check_record_readable,
    last_round,
    next_round_number,
    pull_request_ended,
)
from agent_pr_responder.round_record import (
    OutcomeResult,
    Round,
    RoundRecordLookup,
    RoundState,
)


def check_loop_ended(
    repository: RepositoryConfig,
    participants: Participants,
    pull_request: PullRequest,
    round_record: RoundRecordLookup,
) -> Round:
    """Return the last round when no further round will come by itself.

    A round that pushed nothing requested no review, so the loop is over after
    it; after a round that pushed, the loop is over only at `round_limit`.

    Raises:
        RoundRefusedError: for the first of D1's conditions that holds.
    """
    url = pull_request.url
    check_record_readable(url, round_record)
    check_pull_request(participants, pull_request)
    last = last_round(round_record)
    if last is None:
        raise RoundRefusedError(f"{url} has no round record")
    outcome = last.outcome
    if outcome is not None:
        # A `merging` marker is closed by the end rule even when `round_limit`
        # was raised after it was written, so it skips the later conditions.
        if outcome.result is OutcomeResult.MERGING:
            return last
        raise RoundRefusedError(pull_request_ended(outcome.result))
    if last.state is RoundState.STARTED:
        raise RoundRefusedError(f"round {last.number} of {url} is still started")
    if last.state is RoundState.HANDED_TO_PERSON:
        raise RoundRefusedError(f"round {last.number} was handed to a person")
    # The number of rounds recorded: `next_round_number` is one more.
    rounds = next_round_number(round_record) - 1
    if last.head_after is not None and rounds < repository.round_limit:
        raise RoundRefusedError(f"round {last.number} waits for a review")
    return last
