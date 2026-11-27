"""Everything `findings` and slice 101's `respond` read about a pull request."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from review_agent.config import RepositoryConfig, load_config, lookup_repository
from review_agent.findings import FindingSelection, select_findings
from review_agent.host.port import HostPort, Operator, PullRequest
from review_agent.round_record import RoundRecordLookup, find_round_record
from review_agent.target import PullRequestRef, parse_pull_request_url

BeforeFindings = Callable[
    [RepositoryConfig, Operator, PullRequest, RoundRecordLookup], None
]


@dataclass(frozen=True)
class ReviewState:
    """The pull request, its configuration, the round record and the findings."""

    ref: PullRequestRef
    repository: RepositoryConfig
    operator: Operator
    pull_request: PullRequest
    round_record: RoundRecordLookup
    selection: FindingSelection


def read_review_state(
    url: str,
    config_path: Path,
    host: HostPort,
    before_findings: BeforeFindings | None = None,
) -> ReviewState:
    """Read everything about the pull request at `url`, refusing before any host call.

    `before_findings`, when given, runs after the round record is looked up and
    before the review threads are read; whatever it raises stops the read.

    Raises:
        TargetError, ConfigError, RepositoryNotConfiguredError: before the host
            is contacted.
        HostError, FindingError, and the command errors: from the host reads.
    """
    ref = parse_pull_request_url(url)
    config = load_config(config_path)
    repository = lookup_repository(config, ref, config_path)
    operator = host.identify_operator(ref.host)
    pull_request = host.read_pull_request(ref)
    round_record = find_round_record(host.read_comments(ref), operator)
    if before_findings is not None:
        before_findings(repository, operator, pull_request, round_record)
    selection = select_findings(
        host.read_review_threads(ref), repository.reviewers, operator
    )
    return ReviewState(
        ref=ref,
        repository=repository,
        operator=operator,
        pull_request=pull_request,
        round_record=round_record,
        selection=selection,
    )
