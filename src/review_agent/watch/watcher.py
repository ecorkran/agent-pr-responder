"""One pass over the operator's open pull requests (slice 103 design, Data Flow)."""

from __future__ import annotations

import logging
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

from review_agent.config import Config, load_config, repository_key, require_watch
from review_agent.errors import ConfigError, ReviewAgentError
from review_agent.host.port import HostPort
from review_agent.respond_report import render_respond_report
from review_agent.review_state import read_round_context
from review_agent.round import answered_review, run_round
from review_agent.target import parse_pull_request_url
from review_agent.terminal_escape import escape_control_characters
from review_agent.utc_time import format_utc
from review_agent.watch.decide_watch import decide_watch
from review_agent.watch.line_labels import LineLabel
from review_agent.watch.poll_result import PollResult
from review_agent.watch.watch_decision import WatchDecision
from review_agent.worker import Worker
from review_agent.workspace import Workspace

logger = logging.getLogger(__name__)


class Watcher:
    """Examines every listed pull request and runs the rounds that are due.

    Everything it says goes to `echo`; errors go to the log. It keeps only the
    line it last printed for each pull request, and that for output alone.
    """

    def __init__(
        self,
        config_path: Path,
        host: HostPort,
        workspace: Workspace,
        worker: Worker,
        now: Callable[[], datetime],
        echo: Callable[[str], None],
        *,
        dry_run: bool,
    ) -> None:
        """Keep what every poll uses; a dry run examines and runs no round."""
        self._config_path = config_path
        self._host = host
        self._workspace = workspace
        self._worker = worker
        self._now = now
        self._echo = echo
        self._dry_run = dry_run
        self._printed: dict[str, str] = {}

    def announce(self, config: Config) -> None:
        """Print, for each host, the configured repositories on it."""
        for host, keys in _repositories_by_host(config).items():
            self._echo(f"watching {host}: {', '.join(keys)}")

    def poll(self) -> PollResult:
        """Make one pass: list each host, then attend to each pull request.

        No `ReviewAgentError` is raised: each is logged and marks the poll
        failed.
        """
        try:
            config = load_config(self._config_path)
            watch_config = require_watch(config, self._config_path)
        except ConfigError as error:
            # Not raised: the watcher goes on, and the next poll reads the file
            # again (D5).
            logger.exception("the poll failed: %s", error)
            return PollResult(failed=True, poll_seconds=None)
        listed, failed_hosts = self._list_hosts(list(_repositories_by_host(config)))
        failed = bool(failed_hosts)
        for url in listed:
            if repository_key(parse_pull_request_url(url)) not in config.repositories:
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
                listed += self._host.list_open_pull_requests(host)
            except ReviewAgentError as error:
                # Not raised (D4): this loop is the service's boundary, and one
                # host's failure must not keep the others from being examined.
                logger.exception("cannot list pull requests on %s: %s", host, error)
                failed_hosts.add(host)
        return listed, failed_hosts

    def _attend(self, url: str) -> bool:
        """Examine one pull request and run its round when due; False on failure."""
        try:
            decision = self._examine(url)
            self._print_decision(url, decision)
            if not decision.run or self._dry_run:
                return True
            run = run_round(
                url,
                self._config_path,
                self._host,
                self._workspace,
                self._worker,
                self._now,
                dry_run=False,
                unattended=True,
            )
        except ReviewAgentError as error:
            # Not raised (D4): this loop is the service's boundary, and one pull
            # request's failure must not stop the watcher.
            logger.exception("%s: %s", url, error)
            return False
        # `echo` ends the line itself, so the output equals what `respond` prints.
        self._echo(render_respond_report(run).removesuffix("\n"))
        # A carried failure is already recorded as a hand-off and logged.
        return run.failure is None

    def _examine(self, url: str) -> WatchDecision:
        """Read what the decision needs, and decide."""
        context = read_round_context(url, self._config_path, self._host)
        reviews = self._host.read_reviews(context.ref)
        review = answered_review(reviews, context.repository.reviewers)
        return decide_watch(context, review, self._now())

    def _print_decision(self, url: str, decision: WatchDecision) -> None:
        """Print the pull request's line unless it is the one last printed for it."""
        if not decision.run:
            label = LineLabel.NO_ROUND
        else:
            label = LineLabel.WOULD_RUN if self._dry_run else LineLabel.RUN
        body = escape_control_characters(f"{url}  {label}: {decision.explanation}")
        if self._printed.get(url) == body:
            return
        self._echo(f"{format_utc(self._now())}  {body}")
        self._printed[url] = body

    def _forget_unlisted(self, listed: list[str], failed_hosts: set[str]) -> None:
        """Drop the line of each pull request no longer listed.

        A host whose listing failed said nothing, so its lines are kept.
        """
        for url in set(self._printed) - set(listed):
            if parse_pull_request_url(url).host.lower() not in failed_hosts:
                del self._printed[url]


def _repositories_by_host(config: Config) -> dict[str, list[str]]:
    """The configured repository keys of each host, hosts and keys sorted."""
    by_host: dict[str, list[str]] = {}
    for key in sorted(config.repositories):
        host, _, _ = key.partition("/")
        by_host.setdefault(host, []).append(key)
    return dict(sorted(by_host.items()))
