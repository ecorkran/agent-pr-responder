"""One pass over the operator's open pull requests (slice 103 design, Data Flow)."""

from __future__ import annotations

import logging
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

from agent_pr_responder.config import (
    REPOSITORIES_KEY,
    Config,
    load_config,
    repository_key,
    require_watch,
)
from agent_pr_responder.errors import (
    AgentPrResponderError,
    ConfigError,
)
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.respond_report import render_respond_report
from agent_pr_responder.settings_source import SettingsSource
from agent_pr_responder.target import parse_pull_request_url
from agent_pr_responder.watch.attend_fix import (
    FixTools,
    end_or_idle,
    examine,
    run_due_round,
)
from agent_pr_responder.watch.line_labels import LineLabel
from agent_pr_responder.watch.poll_result import PollResult
from agent_pr_responder.watch.printed_lines import PrintedLines
from agent_pr_responder.watch.watch_decision import WatchDecision
from agent_pr_responder.worker import Worker
from agent_pr_responder.workspace import Workspace

logger = logging.getLogger(__name__)


class Watcher:
    """Examines every listed pull request and runs the rounds that are due.

    Everything it says goes to `echo`; errors go to the log. It keeps only the
    line it last printed for each pull request, and that for output alone.
    """

    def __init__(
        self,
        config_path: Path,
        settings: SettingsSource,
        host: HostPort,
        workspace: Workspace,
        worker: Worker,
        now: Callable[[], datetime],
        echo: Callable[[str], None],
        *,
        dry_run: bool,
    ) -> None:
        """Keep what every poll uses; a dry run examines and runs no round.

        `config_path` is for the list of repositories, the interval and the hint
        on merging. What applies to a pull request comes from `settings`.
        """
        self._config_path = config_path
        self._tools = FixTools(settings, host, workspace, worker, now, config_path)
        self._echo = echo
        self._dry_run = dry_run
        self._lines = PrintedLines(echo, now)

    def start(self) -> int:
        """Print, for each host, the configured repositories on it.

        Raises:
            ConfigError: the file does not load, has no `watch` table or names no
                repository.
        """
        config = load_config(self._config_path)
        interval = require_watch(config, self._config_path).poll_seconds
        if not config.personal_repositories():
            raise ConfigError(
                f"configuration {self._config_path} names no repository under "
                f"{REPOSITORIES_KEY}"
            )
        for host, keys in _repositories_by_host(config).items():
            self._echo(f"watching {host}: {', '.join(keys)}")
        return interval

    def poll(self) -> PollResult:
        """Make one pass: list each host, then attend to each pull request.

        No `AgentPrResponderError` is raised: each is logged and marks the poll
        failed.
        """
        try:
            config = load_config(self._config_path)
            watch_config = require_watch(config, self._config_path)
            repositories = config.personal_repositories()
        except ConfigError as error:
            # Not raised: the watcher goes on, and the next poll reads the file
            # again (D5).
            logger.exception("the poll failed: %s", error)
            return PollResult(failed=True, poll_seconds=None)
        listed, failed_hosts = self._list_hosts(list(_repositories_by_host(config)))
        failed = bool(failed_hosts)
        for url in listed:
            if repository_key(parse_pull_request_url(url)) not in repositories:
                continue
            if not self._attend(url):
                failed = True
        self._forget_unlisted(listed, failed_hosts)
        return PollResult(failed=failed, poll_seconds=watch_config.poll_seconds)

    def _list_hosts(self, hosts: list[str]) -> tuple[list[str], set[str]]:
        """The operator's open pull requests, and the hosts whose listing failed."""
        listed: list[str] = []
        failed_hosts: set[str] = set()
        for host in hosts:
            try:
                listed += self._tools.host.list_open_pull_requests(host)
            except AgentPrResponderError as error:
                # Not raised (D4): this loop is the service's boundary, and one
                # host's failure must not keep the others from being examined.
                logger.exception("cannot list pull requests on %s: %s", host, error)
                failed_hosts.add(host)
        return listed, failed_hosts

    def _attend(self, url: str) -> bool:
        """Examine one pull request, then run its round or apply the end rule.

        Returns False on failure. The end rule is applied only to a pull request
        with no round to run, so never in the poll that ran its round.
        """
        tools = self._tools
        try:
            context, decision = examine(url, tools.settings, tools.host, tools.now)
            if decision.run:
                return self._run_due_round(url, decision)
            label, text = end_or_idle(
                url, context, decision, tools, dry_run=self._dry_run
            )
            self._lines.say(url, f"{label}: {text}")
        except AgentPrResponderError as error:
            # Not raised (D4): this loop is the service's boundary, and one pull
            # request's failure must not stop the watcher.
            logger.exception("%s: %s", url, error)
            return False
        return True

    def _run_due_round(self, url: str, decision: WatchDecision) -> bool:
        """Print the run line and, outside a dry run, run the round."""
        label = LineLabel.WOULD_RUN if self._dry_run else LineLabel.RUN
        self._lines.say(url, f"{label}: {decision.explanation}")
        if self._dry_run:
            return True
        run = run_due_round(url, self._tools)
        # `echo` ends the line itself, so the output equals what `respond` prints.
        self._echo(render_respond_report(run).removesuffix("\n"))
        # A carried failure is already recorded as a hand-off and logged.
        return run.failure is None

    def _forget_unlisted(self, listed: list[str], failed_hosts: set[str]) -> None:
        """Drop the line of each pull request no longer listed.

        A host whose listing failed said nothing, so its lines are kept.
        """
        self._lines.forget(
            lambda url: (
                url not in listed
                and parse_pull_request_url(url).host.lower() not in failed_hosts
            )
        )


def _repositories_by_host(config: Config) -> dict[str, list[str]]:
    """The configured repository keys of each host, hosts and keys sorted."""
    by_host: dict[str, list[str]] = {}
    for key in sorted(config.personal_repositories()):
        host, _, _ = key.partition("/")
        by_host.setdefault(host, []).append(key)
    return dict(sorted(by_host.items()))
