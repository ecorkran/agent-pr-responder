"""Everything `findings` and `respond` read about a pull request."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.findings import FindingSelection, select_findings
from agent_pr_responder.host.port import HostPort, PullRequest
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_context import PullRequestContext, RoundContext
from agent_pr_responder.round_record import (
    RoundRecordLookup,
    find_owner_record,
    find_round_record,
)
from agent_pr_responder.settings_source import (
    FixSettings,
    OffSettings,
    PullRequestSettings,
    SettingsSource,
    describe_no_round,
)
from agent_pr_responder.target import PullRequestRef, parse_pull_request_url


@dataclass(frozen=True)
class ReviewState:
    """What was read of a pull request, and its findings."""

    context: PullRequestContext
    selection: FindingSelection
    # Whose threads are findings, besides Squadron's.
    reviewers: tuple[str, ...]


@dataclass(frozen=True)
class _ReadContext:
    """A `PullRequestContext` with nothing that belongs to one mode."""

    ref: PullRequestRef
    participants: Participants
    pull_request: PullRequest
    round_record: RoundRecordLookup


def read_settings(
    url: str, settings: SettingsSource, host: HostPort
) -> tuple[PullRequestRef, PullRequest, PullRequestSettings]:
    """Read the pull request and what applies to it, and nothing further.

    Raises:
        TargetError, ConfigError, RepositoryNotConfiguredError: before the host
            is contacted.
        HostError and the command errors: from the host reads.
        SettingsError: the repository's settings file is missing or wrong.
    """
    ref = parse_pull_request_url(url)
    repository = settings.for_repository(ref)
    writer = repository.read_writer(host)
    pull_request = host.read_pull_request(ref)
    return ref, pull_request, repository.for_pull_request(writer, pull_request, host)


def read_round_context(
    url: str, settings: SettingsSource, host: HostPort
) -> RoundContext:
    """Read up to the round record, refusing a bad target before any host call.

    Raises:
        The errors of `read_settings`.
        RoundRefusedError: its author's pull requests get no rounds. No comment
            is read.
        HostError and the command errors: the comments cannot be read.
    """
    ref, pull_request, found = read_settings(url, settings, host)
    if not isinstance(found.settings, FixSettings):
        raise RoundRefusedError(f"{url}: {describe_no_round(found.settings)}")
    comments = host.read_comments(ref)
    return RoundContext(
        ref=ref,
        repository=found.settings.repository,
        participants=found.participants,
        pull_request=pull_request,
        round_record=find_round_record(comments, found.participants),
        instructions=found.settings.instructions,
        owner_record=find_owner_record(comments, found.participants),
    )


def read_findings(context: RoundContext, host: HostPort) -> FindingSelection:
    """Read the review threads and select the findings.

    Raises:
        HostError, FindingError and the command errors.
    """
    return _select(context, context.repository.reviewers, host)


def read_review_state(
    url: str, settings: SettingsSource, host: HostPort
) -> ReviewState:
    """Read what `findings` shows, whether its findings are fixed or listed.

    Raises:
        The errors of `read_settings` and `read_findings`.
        RoundRefusedError: nothing is done with the author's pull requests.
    """
    ref, pull_request, found = read_settings(url, settings, host)
    mode = found.settings
    if isinstance(mode, OffSettings):
        raise RoundRefusedError(f"{url}: {describe_no_round(mode)}")
    reviewers = (
        mode.repository.reviewers if isinstance(mode, FixSettings) else mode.reviewers
    )
    record = find_round_record(host.read_comments(ref), found.participants)
    context = _ReadContext(ref, found.participants, pull_request, record)
    selection = _select(context, reviewers, host)
    return ReviewState(context, selection, tuple(reviewers))


def _select(
    context: PullRequestContext, reviewers: Sequence[str], host: HostPort
) -> FindingSelection:
    threads = host.read_review_threads(context.ref)
    return select_findings(threads, reviewers, context.participants, context.ref)
