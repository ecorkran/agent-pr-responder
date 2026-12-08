"""What a round knows about a pull request before it reads the findings."""

from __future__ import annotations

from dataclasses import dataclass

from agent_review.config import RepositoryConfig
from agent_review.host.port import Operator, PullRequest
from agent_review.round_record import RoundRecordLookup
from agent_review.target import PullRequestRef


@dataclass(frozen=True)
class RoundContext:
    """The pull request, its configuration, the operator and the round record."""

    ref: PullRequestRef
    repository: RepositoryConfig
    operator: Operator
    pull_request: PullRequest
    round_record: RoundRecordLookup
