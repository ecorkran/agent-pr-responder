"""What a round knows about a pull request before it reads the findings."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.host.port import PullRequest
from agent_pr_responder.participants import Participants
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.round_record import RoundRecordLookup
from agent_pr_responder.target import PullRequestRef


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
