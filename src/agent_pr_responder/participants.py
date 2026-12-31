"""Who takes part in a pull request besides its reviewers (slice 110 design, D4)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from agent_pr_responder.host.port import Operator
from agent_pr_responder.logins import login_in


class Authored(Protocol):
    """Anything the host reports with an author: a pull request, a comment, a review."""

    @property
    def author_login(self) -> str | None:
        """The author's login; None for a deleted account."""
        ...


@dataclass(frozen=True)
class Participants:
    """The account the agent writes as, and the person who owns the pull request.

    The round record is the writer's. What either of them wrote reaches the
    worker, answers a thread when it is the last comment, and is a Squadron
    review when it carries Squadron's marker. In an instance for one person both
    are the signed-in login.
    """

    host: str
    writer: str
    # None when the account that opened the pull request was deleted.
    owner: str | None

    @classmethod
    def for_one_person(cls, operator: Operator) -> Participants:
        """The operator in both roles, whoever opened the pull request."""
        return cls(host=operator.host, writer=operator.login, owner=operator.login)

    def is_writer(self, item: Authored) -> bool:
        """Whether the agent's own account wrote `item`."""
        return login_in(item.author_login, [self.writer])

    def is_owner(self, item: Authored) -> bool:
        """Whether the pull request's owner wrote `item`."""
        return self.owner is not None and login_in(item.author_login, [self.owner])

    def takes_part(self, item: Authored) -> bool:
        """Whether the writer or the owner wrote `item`."""
        return self.is_writer(item) or self.is_owner(item)
