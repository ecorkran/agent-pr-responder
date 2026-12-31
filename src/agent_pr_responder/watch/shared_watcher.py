"""One pass over a shared instance's repositories (slice 110 design, Data Flow)."""

from __future__ import annotations

import logging
from collections.abc import Callable
from datetime import datetime
from functools import partial
from pathlib import Path
from typing import Protocol

from agent_pr_responder.config import Config, repository_key, require_watch
from agent_pr_responder.errors import (
    AgentPrResponderError,
    ConfigError,
    SettingsError,
)
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.host.port import HostPort, OpenPullRequest
from agent_pr_responder.logins import DELETED_ACCOUNT
from agent_pr_responder.repository_access import RepositoryAccess
from agent_pr_responder.target import RepositoryRef, parse_pull_request_url
from agent_pr_responder.team_settings import (
    SETTINGS_PATH,
    KnownSettings,
    SharedSettingsSource,
    no_settings_file,
)
from agent_pr_responder.watch.attend_shared import RepositoryWork, attend_shared
from agent_pr_responder.watch.line_labels import LineLabel
from agent_pr_responder.watch.poll_result import PollResult
from agent_pr_responder.watch.printed_lines import PrintedLines
from agent_pr_responder.work_limit import WorkStarts
from agent_pr_responder.worker import Worker

logger = logging.getLogger(__name__)

FORK_REASON = "it comes from a fork; forks are not supported"
RUN_LABELS = frozenset({LineLabel.RUN, LineLabel.WOULD_RUN})


class SharedWork(Protocol):
    """What the pass needs of the instance it runs in."""

    @property
    def config_path(self) -> Path:
        """The configuration file."""
        ...

    @property
    def settings(self) -> SharedSettingsSource:
        """The settings, read anew at each question."""
        ...

    def load_config(self) -> Config:
        """The configuration as it is now, still fit for this instance."""
        ...

    def access(self, ref: RepositoryRef, purpose: TokenPurpose) -> RepositoryAccess:
        """How one purpose reaches a repository."""
        ...


class SharedWatcher:
    """Attends to every open pull request of each repository it may serve.

    Nothing one repository does keeps the next from its turn.
    """

    def __init__(
        self,
        instance: SharedWork,
        worker: Worker,
        starts: WorkStarts,
        now: Callable[[], datetime],
        echo: Callable[[str], None],
        *,
        dry_run: bool,
    ) -> None:
        """Keep what every poll uses; a dry run reads and does no work."""
        self._instance = instance
        self._worker = worker
        self._starts = starts
        self._now = now
        self._echo = echo
        self._dry_run = dry_run
        self._lines = PrintedLines(echo, now)

    def start(self) -> int:
        """Print the host and the repositories, and return the interval.

        Raises:
            ConfigError: the file does not load or has no `watch` table.
        """
        config = self._instance.load_config()
        interval = require_watch(config, self._instance.config_path).poll_seconds
        app, service = config.shared_instance()
        keys = ", ".join(sorted(key.lower() for key in service.repositories))
        self._echo(f"watching {app.host} as {app.slug}: {keys}")
        return interval

    def poll(self) -> PollResult:
        """Go through the repositories once, in key order.

        No `AgentPrResponderError` is raised: each is logged and marks the poll
        failed.
        """
        try:
            config = self._instance.load_config()
            interval = require_watch(config, self._instance.config_path).poll_seconds
            _, service = config.shared_instance()
        except ConfigError as error:
            # Not raised: the next poll reads the file again.
            logger.exception("the poll failed: %s", error)
            return PollResult(failed=True, poll_seconds=None)
        failed = False
        # What still has a line: the pull requests listed, and each repository
        # whose listing failed, with all the lines it had.
        listed: set[str] = set()
        unread: set[str] = set()
        for written in sorted(service.repositories, key=str.lower):
            key = written.lower()
            work = self._work_for(written, service.repositories[written].daily_jobs)
            try:
                worked = self._attend_repository(written, work, listed)
            except AgentPrResponderError as error:
                # Not raised: this loop is the service's boundary, and one
                # repository must not keep the others waiting.
                logger.exception("%s: %s", key, error)
                unread.add(key)
                worked = False
            failed = failed or not worked
        self._lines.forget(
            lambda subject: subject not in listed and _key_of(subject) not in unread
        )
        return PollResult(failed=failed, poll_seconds=interval)

    def _work_for(self, written: str, daily_jobs: int) -> RepositoryWork:
        ref = _repository_ref(written)
        return RepositoryWork(
            key=repository_key(ref),
            daily_jobs=daily_jobs,
            settings=self._instance.settings,
            access=partial(self._instance.access, ref),
            worker=self._worker,
            starts=self._starts,
            now=self._now,
            config_path=self._instance.config_path,
        )

    def _attend_repository(
        self, written: str, work: RepositoryWork, listed: set[str]
    ) -> bool:
        """Read the listing with the settings file, then attend to each entry.

        What gets a line is added to `listed`. Returns False when the settings
        file is unusable, or a pull request failed.

        Raises:
            HostError and the command errors: the listing cannot be read.
        """
        ref = _repository_ref(written)
        host = work.access(TokenPurpose.LIST).host
        read = host.read_repository_pull_requests(
            ref.host, ref.owner, ref.repository, SETTINGS_PATH
        )
        if read.settings_text is None:
            listed.add(work.key)
            self._lines.say(work.key, no_settings_file(ref))
            return True
        settings = self._instance.settings.for_repository(ref)
        try:
            known = KnownSettings(settings, read.settings_text)
        except SettingsError as error:
            # The team's mistake, not the service's: said on the repository's
            # line, and the others go on.
            listed.add(work.key)
            self._lines.say(work.key, str(error))
            logger.exception("%s: %s", work.key, error)
            return False
        results: list[bool] = []
        for pull_request in read.pull_requests:
            listed.add(pull_request.url)
            results.append(self._attend(pull_request, known, work, host))
        return all(results)

    def _attend(
        self,
        pull_request: OpenPullRequest,
        known: KnownSettings,
        work: RepositoryWork,
        host: HostPort,
    ) -> bool:
        """Do what one pull request's author chose; return False on failure."""
        url = pull_request.url
        say = partial(self._say, pull_request)
        if pull_request.is_cross_repository:
            say(LineLabel.SKIPPED, FORK_REASON)
            return True
        try:
            attended = attend_shared(
                url,
                known.mode_of(pull_request, host),
                known,
                work,
                say,
                asked=False,
                dry_run=self._dry_run,
            )
        except AgentPrResponderError as error:
            # Not raised: one pull request's failure must not stop the others.
            logger.exception("%s: %s", url, error)
            return False
        if attended.report is not None:
            # `echo` ends the line itself.
            self._echo(attended.report.removesuffix("\n"))
        return attended.failure is None

    def _say(self, pull_request: OpenPullRequest, label: LineLabel, text: str) -> None:
        """Print the line of a pull request, with whose it is."""
        author = pull_request.author_login or DELETED_ACCOUNT
        whose = f"for {author}"
        if label in RUN_LABELS:
            whose = f"fix, {whose}"
        self._lines.say(pull_request.url, f"{label} ({whose}): {text}")


def _repository_ref(key: str) -> RepositoryRef:
    host, owner, name = key.split("/")
    return RepositoryRef(host.lower(), owner, name)


def _key_of(subject: str) -> str:
    """The repository of a line, which is about it or one of its pull requests."""
    if "://" in subject:
        return repository_key(parse_pull_request_url(subject))
    return subject
