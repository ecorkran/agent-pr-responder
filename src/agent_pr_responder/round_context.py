"""What a round knows about a pull request before it reads the findings."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.host.port import PullRequest, PullRequestComment
from agent_pr_responder.participants import Participants
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.round_record import RoundRecordLookup
from agent_pr_responder.target import PullRequestRef


class PullRequestContext(Protocol):
    """What is read of a pull request before its findings, in every mode."""

    @property
    def ref(self) -> PullRequestRef:
        """The pull request's name."""
        ...

    @property
    def participants(self) -> Participants:
        """Who writes, and whose it is."""
        ...

    @property
    def pull_request(self) -> PullRequest:
        """The pull request as the host has it."""
        ...

    @property
    def round_record(self) -> RoundRecordLookup:
        """The writer's round record."""
        ...


def begun_by_owner(record: PullRequestComment) -> str:
    """Why an app leaves a pull request alone, and how to hand it over."""
    return (
        f"its owner's own instance has begun it; to hand it over, delete {record.url}"
    )


@dataclass(frozen=True)
class RoundContext:
    """The pull request, its configuration, the participants, the round record
    and what the owner wants of the worker.
    """

    ref: PullRequestRef
    repository: RepositoryConfig
    participants: Participants
    pull_request: PullRequest
    round_record: RoundRecordLookup
    instructions: PersonInstructions | None = None
    # The round record of the owner's own instance, which only an app looks for.
    owner_record: PullRequestComment | None = None
