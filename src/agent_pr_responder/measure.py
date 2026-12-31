"""The measure: how many reviewed pull requests reached a person (slice 104, D8)."""

from __future__ import annotations

import logging
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from pathlib import Path

from agent_pr_responder.config import load_config
from agent_pr_responder.errors import RoundRecordError
from agent_pr_responder.host.port import HostPort, ListedPullRequest, PullRequestState
from agent_pr_responder.participants import Participants
from agent_pr_responder.round import CRASHED_ROUND_REASON
from agent_pr_responder.round_record import (
    OutcomeResult,
    Round,
    RoundRecord,
    RoundRecordLookup,
    RoundState,
    find_round_record,
)
from agent_pr_responder.target import parse_pull_request_url

logger = logging.getLogger(__name__)


class Ending(StrEnum):
    """How a reviewed pull request stands (D8)."""

    HANDED_TO_PERSON = "handed_to_person"
    READY = "ready"
    MERGED = "merged"
    ENDED_OUTSIDE = "ended_outside"
    IN_LOOP = "in_loop"


def classify_ending(record: RoundRecord, state: PullRequestState) -> Ending:
    """The first of D8's five rules that holds for a record with a round.

    `state` is the pull request's state on the host.
    """
    last = _last(record)
    outcome = None if last.outcome is None else last.outcome.result
    if _was_handed(record, state):
        return Ending.HANDED_TO_PERSON
    if outcome is OutcomeResult.READY:
        return Ending.READY
    if outcome is OutcomeResult.MERGED or (
        outcome is OutcomeResult.MERGING and state is PullRequestState.MERGED
    ):
        return Ending.MERGED
    # Only no outcome, or `merging` (read as none, D4), is left here.
    if state is not PullRequestState.OPEN:
        return Ending.ENDED_OUTSIDE
    return Ending.IN_LOOP


def latest_hand_off_reason(record: RoundRecord, state: PullRequestState) -> str:
    """The reason of the latest hand-off, from an outcome or a handed round.

    Raises:
        RoundRecordError: the latest hand-off has no reason.
        ValueError: the record holds no hand-off (the caller classified it).
    """
    if _started_and_over(_last(record), state):
        return CRASHED_ROUND_REASON
    for round_ in reversed(record.rounds):
        # An outcome is written after its round's own state.
        outcome = round_.outcome
        if outcome is not None and outcome.result is OutcomeResult.HANDED_TO_PERSON:
            return _reason(outcome.reason, round_)
        if round_.state is RoundState.HANDED_TO_PERSON:
            return _reason(round_.reason, round_)
    raise ValueError("the record holds no hand-off")


@dataclass(frozen=True)
class Measure:
    """The counted result over every reviewed pull request (D8, D9)."""

    handed_to_person: int
    ready: int
    merged: int
    ended_outside: int
    in_loop: int
    # (URL, reason of the latest hand-off), in listing order.
    handed: tuple[tuple[str, str], ...]
    # Pull requests whose record cannot be read, apart from every count, and
    # hand-offs with no reason, which are counted as handed as well.
    unreadable: tuple[tuple[str, RoundRecordError], ...]
    # Configured repository keys with no `merge_method`, in the section or at
    # the top of the file, sorted. A section set to "none" chose not to merge.
    sections_without_merge: tuple[str, ...]
    # A shared instance's: what was only listed, for people to fix, and the first
    # day counted. None for one person, whose measure is complete.
    listed: int = 0
    opened_since: date | None = None

    @property
    def reviewed(self) -> int:
        """The pull requests whose record holds a round."""
        return (
            self.handed_to_person
            + self.ready
            + self.merged
            + self.ended_outside
            + self.in_loop
        )

    @property
    def share(self) -> float | None:
        """The part that reached a person; None when nothing was reviewed.

        `ready` is a success of the loop and is not counted (D9).
        """
        if self.reviewed == 0:
            return None
        return (self.handed_to_person + self.ended_outside) / self.reviewed


class MeasureCount:
    """Counts how pull requests stand, one at a time."""

    def __init__(self) -> None:
        """Start with none."""
        self._counts = dict.fromkeys(Ending, 0)
        self._handed: list[tuple[str, str]] = []
        self._unreadable: list[tuple[str, RoundRecordError]] = []

    def add(self, listed: ListedPullRequest, lookup: RoundRecordLookup) -> bool:
        """Count a pull request by its round record; False when it has no round."""
        if lookup.error is not None:
            self.add_unreadable(listed, lookup.error)
            return True
        if lookup.record is None or not lookup.record.rounds:
            return False
        ending = classify_ending(lookup.record, listed.state)
        if ending is Ending.HANDED_TO_PERSON:
            try:
                reason = latest_hand_off_reason(lookup.record, listed.state)
            except RoundRecordError as error:
                # The classification stands, so the pull request counts as
                # handed; the missing reason is listed with the unreadable
                # records, and one bad record does not stop the report.
                logger.exception("the hand-off of %s has no reason", listed.url)
                self.add_unreadable(listed, error)
            else:
                self._handed.append((listed.url, reason))
        self._counts[ending] += 1
        return True

    def add_unreadable(
        self, listed: ListedPullRequest, error: RoundRecordError
    ) -> None:
        """List a pull request whose record cannot be read."""
        self._unreadable.append((listed.url, error))

    def measure(self, sections_without_merge: Iterable[str]) -> Measure:
        """What was counted."""
        return Measure(
            handed_to_person=self._counts[Ending.HANDED_TO_PERSON],
            ready=self._counts[Ending.READY],
            merged=self._counts[Ending.MERGED],
            ended_outside=self._counts[Ending.ENDED_OUTSIDE],
            in_loop=self._counts[Ending.IN_LOOP],
            handed=tuple(self._handed),
            unreadable=tuple(self._unreadable),
            sections_without_merge=tuple(sorted(sections_without_merge)),
        )


def collect_measure(config_path: Path, host: HostPort) -> Measure:
    """List each configured repository's pull requests and count how each stands.

    Raises:
        The configuration's errors, and the host's: a listing or a read of
        comments that fails stops the measure (D8).
    """
    repositories = load_config(config_path).personal_repositories()
    by_host: dict[str, Participants] = {}
    count = MeasureCount()
    for key in sorted(repositories):
        host_name, owner, name = key.split("/")
        if host_name not in by_host:
            by_host[host_name] = Participants.for_one_person(
                host.identify_operator(host_name)
            )
        participants = by_host[host_name]
        for listed in host.list_pull_requests(
            host_name, owner, name, participants.writer
        ):
            ref = parse_pull_request_url(listed.url)
            count.add(listed, find_round_record(host.read_comments(ref), participants))
    return count.measure(k for k, s in repositories.items() if s.merge_method is None)


def _last(record: RoundRecord) -> Round:
    if not record.rounds:
        raise ValueError("the record holds no round")
    return record.rounds[-1]


def _started_and_over(last: Round, state: PullRequestState) -> bool:
    """A `started` last round on a pull request that is not open (slice 103, D1)."""
    return last.state is RoundState.STARTED and state is not PullRequestState.OPEN


def _was_handed(record: RoundRecord, state: PullRequestState) -> bool:
    """Any round, or any outcome, handed to a person; or a crashed last round."""
    if _started_and_over(_last(record), state):
        return True
    return any(
        round_.state is RoundState.HANDED_TO_PERSON
        or (
            round_.outcome is not None
            and round_.outcome.result is OutcomeResult.HANDED_TO_PERSON
        )
        for round_ in record.rounds
    )


def _reason(reason: str | None, round_: Round) -> str:
    if reason is None:
        raise RoundRecordError(
            f"round {round_.number} was handed to a person and records no reason"
        )
    return reason
