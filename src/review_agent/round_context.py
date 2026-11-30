"""What a round knows about a pull request before it reads the findings."""

from __future__ import annotations

from dataclasses import dataclass

from review_agent.config import RepositoryConfig
from review_agent.host.port import Operator, PullRequest
from review_agent.round_record import RoundRecordLookup
from review_agent.target import PullRequestRef


@dataclass(frozen=True)
class RoundContext:
    """The pull request, its configuration, the operator and the round record."""

    ref: PullRequestRef
    repository: RepositoryConfig
    operator: Operator
    pull_request: PullRequest
    round_record: RoundRecordLookup
