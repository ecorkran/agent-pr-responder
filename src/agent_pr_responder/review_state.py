"""Everything `findings` and `respond` read about a pull request."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.findings import FindingSelection, select_findings
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.round_record import find_round_record
from agent_pr_responder.settings_source import (
    FixSettings,
    SettingsSource,
    describe_no_round,
)
from agent_pr_responder.target import parse_pull_request_url


@dataclass(frozen=True)
class ReviewState:
    """A round's context and the findings."""

    context: RoundContext
    selection: FindingSelection


def read_round_context(
    url: str, settings: SettingsSource, host: HostPort
) -> RoundContext:
    """Read up to the round record, refusing a bad target before any host call.

    Raises:
        TargetError, ConfigError, RepositoryNotConfiguredError: before the host
            is contacted.
        HostError and the command errors: from the host reads.
        SettingsError: the repository's settings file is missing or wrong.
        RoundRefusedError: its author's pull requests get no rounds. No comment
            is read.
    """
    ref = parse_pull_request_url(url)
    repository = settings.for_repository(ref)
    writer = repository.read_writer(host)
    pull_request = host.read_pull_request(ref)
    found = repository.for_pull_request(writer, pull_request, host)
    if not isinstance(found.settings, FixSettings):
        raise RoundRefusedError(f"{url}: {describe_no_round(found.settings)}")
    round_record = find_round_record(host.read_comments(ref), found.participants)
    return RoundContext(
        ref=ref,
        repository=found.settings.repository,
        participants=found.participants,
        pull_request=pull_request,
        round_record=round_record,
        instructions=found.settings.instructions,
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


def read_review_state(
    url: str, settings: SettingsSource, host: HostPort
) -> ReviewState:
    """Read everything about the pull request at `url`.

    Raises:
        The errors of `read_round_context` and `read_findings`.
    """
    context = read_round_context(url, settings, host)
    return ReviewState(context=context, selection=read_findings(context, host))
