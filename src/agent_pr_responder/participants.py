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

    @property
    def author_is_bot(self) -> bool:
        """Whether the author is an app, whose login is then its slug."""
        ...


@dataclass(frozen=True)
class Participants:
    """The account the agent writes as, and the person who owns the pull request.

    The round record is the writer's. What either of them wrote reaches the
    worker, answers a thread when it is the last comment, and is a Squadron
    review when it carries Squadron's marker. In an instance for one person both
    are the signed-in login.

    An app is matched by its slug and by being an app, so a person whose login
    is the same is not taken for it.
    """

    host: str
    # An app's slug, without `[bot]`, when `writer_is_app`.
    writer: str
    # None when the account that opened the pull request was deleted.
    owner: str | None
    writer_is_app: bool = False
    owner_is_app: bool = False

    @classmethod
    def for_one_person(cls, operator: Operator) -> Participants:
        """The operator in both roles, whoever opened the pull request."""
        return cls(host=operator.host, writer=operator.login, owner=operator.login)

    @property
    def is_one_person(self) -> bool:
        """Whether one account has both roles."""
        return (
            login_in(self.owner, [self.writer])
            and self.writer_is_app == self.owner_is_app
        )

    def is_writer(self, item: Authored) -> bool:
        """Whether the agent's own account wrote `item`."""
        return _matches(item, self.writer, self.writer_is_app)

    def is_owner(self, item: Authored) -> bool:
        """Whether the pull request's owner wrote `item`."""
        return self.owner is not None and _matches(item, self.owner, self.owner_is_app)

    def takes_part(self, item: Authored) -> bool:
        """Whether the writer or the owner wrote `item`."""
        return self.is_writer(item) or self.is_owner(item)


def _matches(item: Authored, login: str, is_app: bool) -> bool:
    """Whether the account `login` wrote `item`; an app's items are a bot's."""
    return login_in(item.author_login, [login]) and (item.author_is_bot or not is_app)
