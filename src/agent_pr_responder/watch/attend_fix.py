"""The steps for a pull request that gets rounds, whoever's instance runs them."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from agent_pr_responder.end import check_loop_ended, end_pull_request
from agent_pr_responder.errors import RoundRefusedError
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.review_state import read_round_context
from agent_pr_responder.round import RoundRun, answered_review, run_round
from agent_pr_responder.round_context import RoundContext
from agent_pr_responder.settings_source import SettingsSource
from agent_pr_responder.watch.decide_watch import decide_watch
from agent_pr_responder.watch.end_line import end_line
from agent_pr_responder.watch.line_labels import LineLabel
from agent_pr_responder.watch.watch_decision import WatchDecision
from agent_pr_responder.worker import Worker
from agent_pr_responder.workspace import Workspace


@dataclass(frozen=True)
class FixTools:
    """What a round and the end rule are run with."""

    settings: SettingsSource
    host: HostPort
    workspace: Workspace
    worker: Worker
    now: Callable[[], datetime]
    # For the hint on how to turn merging on.
    config_path: Path


def examine(
    url: str, settings: SettingsSource, host: HostPort, now: Callable[[], datetime]
) -> tuple[RoundContext, WatchDecision]:
    """Read what the decision needs, and decide."""
    context = read_round_context(url, settings, host)
    reviews = host.read_reviews(context.ref)
    review = answered_review(
        reviews, context.repository.reviewers, context.participants, context.ref
    )
    return context, decide_watch(context, review, now())


def run_due_round(url: str, tools: FixTools) -> RoundRun:
    """Run the round of a decision to run one."""
    return run_round(
        url,
        tools.settings,
        tools.host,
        tools.workspace,
        tools.worker,
        tools.now,
        dry_run=False,
        unattended=True,
    )


def end_or_idle(
    url: str,
    context: RoundContext,
    decision: WatchDecision,
    tools: FixTools,
    *,
    dry_run: bool,
) -> tuple[LineLabel, str]:
    """Apply the end rule when the loop is over, else say why there is no round.

    Returns the pull request's line.
    """
    try:
        check_loop_ended(
            context.repository,
            context.participants,
            context.pull_request,
            context.round_record,
        )
    except RoundRefusedError:
        # Not raised and not logged: "the loop is not over" is an ordinary
        # answer, and the "no round" line says why.
        return LineLabel.NO_ROUND, decision.explanation
    run = end_pull_request(
        url, tools.settings, tools.host, tools.workspace, tools.now, dry_run=dry_run
    )
    return end_line(run, tools.config_path)
