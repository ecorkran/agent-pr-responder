"""The measure over every author of a shared instance (slice 110 design, D11)."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace
from datetime import datetime, timedelta

from agent_pr_responder.config import AppConfig, SharedConfig, repository_key
from agent_pr_responder.errors import RoundRecordError, SettingsError
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.listing.list_comment import find_list_comment
from agent_pr_responder.measure import Measure, MeasureCount
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_record import find_round_record
from agent_pr_responder.target import RepositoryRef, parse_pull_request_url
from agent_pr_responder.team_settings import SETTINGS_PATH, parse_team_file

# A repository's whole history can be more than a search returns.
MEASURED_PERIOD = timedelta(days=90)


def collect_shared_measure(
    app: AppConfig,
    service: SharedConfig,
    host_of: Callable[[RepositoryRef], HostPort],
    now: datetime,
) -> Measure:
    """Count everybody's pull requests of the last 90 days by the app's records.

    A pull request with a round counts as it does for one person. One with only a
    list comment is counted apart: there a person was meant to do the work.

    Raises:
        The host's errors: a part is never counted as the whole.
    """
    since = (now - MEASURED_PERIOD).date()
    # Records are found by who wrote them, whoever owns the pull request.
    participants = Participants(app.host, app.slug, None, writer_is_app=True)
    count = MeasureCount()
    only_listed = 0
    without_merge: list[str] = []
    for key in sorted(service.repositories, key=str.lower):
        _, owner, name = key.split("/")
        ref = RepositoryRef(app.host, owner, name)
        host = host_of(ref)
        if _never_merges(host, ref):
            without_merge.append(repository_key(ref))
        for listed in host.list_pull_requests(app.host, owner, name, None, since):
            comments = host.read_comments(parse_pull_request_url(listed.url))
            if count.add(listed, find_round_record(comments, participants)):
                continue
            try:
                only_listed += find_list_comment(comments, participants) is not None
            except RoundRecordError as error:
                # Said with the unreadable records; the rest is counted.
                count.add_unreadable(listed, error)
    measure = count.measure(without_merge)
    return replace(measure, listed=only_listed, opened_since=since)


def _never_merges(host: HostPort, ref: RepositoryRef) -> bool:
    """Whether the team has settings, and they let nothing be merged."""
    text = host.read_settings_file(ref.host, ref.owner, ref.repository, SETTINGS_PATH)
    if text is None:
        return False
    try:
        return parse_team_file(text).merge_method is None
    except SettingsError:
        # Logged where it is parsed. The watcher says it on every change; the
        # counts do not depend on it.
        return False
