"""A settings source that answers what a test gives it, for each repository."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import RepositoryNotConfiguredError
from agent_pr_responder.host.port import HostPort, Operator
from agent_pr_responder.participants import Authored, Participants
from agent_pr_responder.settings_source import (
    FixSettings,
    PullRequestSettings,
    RepositorySettings,
)
from agent_pr_responder.target import PullRequestRef


@dataclass(frozen=True)
class FixedSettings:
    """One account writes everywhere; the owner is whoever opened the pull request.

    This is what a shared instance is to the round and the end rule. `sections`
    is keyed by the pull request's repository name.
    """

    writer: str
    sections: Mapping[str, RepositoryConfig]

    def for_repository(self, ref: PullRequestRef) -> RepositorySettings:
        section = self.sections.get(ref.repository)
        if section is None:
            raise RepositoryNotConfiguredError(f"no settings for {ref.repository}")
        return _Fixed(Operator(ref.host, self.writer), section)


@dataclass(frozen=True)
class _Fixed:
    writer: Operator
    section: RepositoryConfig

    def read_writer(self, host: HostPort) -> Operator:
        return self.writer

    def for_pull_request(
        self, writer: Operator, pull_request: Authored, host: HostPort
    ) -> PullRequestSettings:
        return PullRequestSettings(
            Participants(writer.host, writer.login, pull_request.author_login),
            FixSettings(self.section),
        )
