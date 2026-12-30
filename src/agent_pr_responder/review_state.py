"""Everything `findings` and `respond` read about a pull request."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from agent_pr_responder.config import load_config, lookup_repository
from agent_pr_responder.findings import FindingSelection, select_findings
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import find_round_record
from agent_pr_responder.target import parse_pull_request_url


@dataclass(frozen=True)
class ReviewState:
    """A round's context and the findings."""

    context: RoundContext
    selection: FindingSelection


def read_round_context(url: str, config_path: Path, host: HostPort) -> RoundContext:
    """Read up to the round record, refusing a bad target before any host call.

    Raises:
        TargetError, ConfigError, RepositoryNotConfiguredError: before the host
            is contacted.
        HostError and the command errors: from the host reads.
    """
    ref = parse_pull_request_url(url)
    config = load_config(config_path)
    repository = lookup_repository(config, ref, config_path)
    participants = Participants.for_one_person(host.identify_operator(ref.host))
    pull_request = host.read_pull_request(ref)
    round_record = find_round_record(host.read_comments(ref), participants)
    return RoundContext(
        ref=ref,
        repository=repository,
        participants=participants,
        pull_request=pull_request,
        round_record=round_record,
    )


def read_findings(context: RoundContext, host: HostPort) -> FindingSelection:
    """Read the review threads and select the findings.

    Raises:
        HostError, FindingError and the command errors.
    """
    return select_findings(
        host.read_review_threads(context.ref),
        context.repository.reviewers,
        context.participants,
        context.ref,
    )


def read_review_state(url: str, config_path: Path, host: HostPort) -> ReviewState:
    """Read everything about the pull request at `url`.

    Raises:
        The errors of `read_round_context` and `read_findings`.
    """
    context = read_round_context(url, config_path, host)
    return ReviewState(context=context, selection=read_findings(context, host))
