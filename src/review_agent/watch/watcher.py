"""One pass over the operator's open pull requests (slice 103 design, Data Flow)."""

from __future__ import annotations

import logging
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

from review_agent.config import Config, load_config, repository_key, require_watch
from review_agent.end import check_loop_ended, end_pull_request
from review_agent.errors import ConfigError, ReviewAgentError, RoundRefusedError
from review_agent.host.port import HostPort
from review_agent.respond_report import render_respond_report
from review_agent.review_state import read_round_context
from review_agent.round import answered_review, run_round
from review_agent.round_context import RoundContext
from review_agent.target import parse_pull_request_url
from review_agent.terminal_escape import escape_control_characters
from review_agent.utc_time import format_utc
from review_agent.watch.decide_watch import decide_watch
from review_agent.watch.end_line import end_line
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
        """Examine one pull request, then run its round or apply the end rule.

        Returns False on failure. The end rule is applied only to a pull request
        with no round to run, so never in the poll that ran its round.
        """
        try:
            context, decision = self._examine(url)
            if decision.run:
                return self._run_due_round(url, decision)
            self._end_or_idle(url, context, decision)
        except ReviewAgentError as error:
            # Not raised (D4): this loop is the service's boundary, and one pull
            # request's failure must not stop the watcher.
            logger.exception("%s: %s", url, error)
            return False
        return True

    def _run_due_round(self, url: str, decision: WatchDecision) -> bool:
        """Print the run line and, outside a dry run, run the round."""
        label = LineLabel.WOULD_RUN if self._dry_run else LineLabel.RUN
        self._print_line(url, label, decision.explanation)
        if self._dry_run:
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
        # `echo` ends the line itself, so the output equals what `respond` prints.
        self._echo(render_respond_report(run).removesuffix("\n"))
        # A carried failure is already recorded as a hand-off and logged.
        return run.failure is None

    def _end_or_idle(
        self, url: str, context: RoundContext, decision: WatchDecision
    ) -> None:
        """Apply the end rule when the loop is over; else print why no round."""
        try:
            check_loop_ended(
                context.repository,
                context.operator,
                context.pull_request,
                context.round_record,
            )
        except RoundRefusedError:
            # Not raised and not logged: "the loop is not over" is an ordinary
            # answer, and the "no round" line says why.
            self._print_line(url, LineLabel.NO_ROUND, decision.explanation)
            return
        run = end_pull_request(
            url,
            self._config_path,
            self._host,
            self._workspace,
            self._now,
            dry_run=self._dry_run,
        )
        label, text = end_line(run, self._config_path)
        self._print_line(url, label, text)

    def _examine(self, url: str) -> tuple[RoundContext, WatchDecision]:
        """Read what the decision needs, and decide."""
        context = read_round_context(url, self._config_path, self._host)
        reviews = self._host.read_reviews(context.ref)
        review = answered_review(reviews, context.repository.reviewers)
        return context, decide_watch(context, review, self._now())

    def _print_line(self, url: str, label: LineLabel, text: str) -> None:
        """Print the pull request's line unless it is the one last printed for it."""
        body = escape_control_characters(f"{url}  {label}: {text}")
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
