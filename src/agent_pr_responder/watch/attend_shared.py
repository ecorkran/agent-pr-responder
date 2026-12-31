"""All the work of a shared instance for one pull request (slice 110, D13)."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from functools import partial
from pathlib import Path
from typing import Protocol

from agent_pr_responder.config import Config, repository_key
from agent_pr_responder.errors import FindingError, RoundRefusedError
from agent_pr_responder.findings import unanswered_findings
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.host.port import HostPort
from agent_pr_responder.list_report import render_list_report
from agent_pr_responder.listing.decide_list import ListStep
from agent_pr_responder.listing.list_context import read_list_situation
from agent_pr_responder.listing.run_list import run_list
from agent_pr_responder.repository_access import RepositoryAccess
from agent_pr_responder.review_state import read_findings, read_round_context
from agent_pr_responder.round import RoundRun, run_round
from agent_pr_responder.round_context import RoundContext, begun_by_owner
from agent_pr_responder.settings_source import (
    FixSettings,
    ListSettings,
    OffSettings,
    SettingsSource,
)
from agent_pr_responder.target import RepositoryRef
from agent_pr_responder.team_settings import SharedSettingsSource
from agent_pr_responder.watch.attend_fix import (
    FixTools,
    end_or_idle,
    examine,
    run_due_round,
)
from agent_pr_responder.watch.attended import Attended, round_attended
from agent_pr_responder.watch.line_labels import LineLabel
from agent_pr_responder.work_limit import CountingWorker, JobKind, WorkStarts
from agent_pr_responder.worker import Worker

Say = Callable[[LineLabel, str], None]


@dataclass(frozen=True)
class RepositoryWork:
    """What the instance has for one repository."""

    # The repository's configured key, which its starts are counted by.
    key: str
    daily_jobs: int
    # Reads the settings anew, so a job goes by what holds when it starts.
    settings: SettingsSource
    access: Callable[[TokenPurpose], RepositoryAccess]
    worker: Worker
    starts: WorkStarts
    now: Callable[[], datetime]
    config_path: Path


class SharedWork(Protocol):
    """What the work needs of the instance it runs in."""

    @property
    def config_path(self) -> Path:
        """The configuration file."""
        ...

    @property
    def settings(self) -> SharedSettingsSource:
        """The settings, read anew at each question."""
        ...

    @property
    def starts(self) -> WorkStarts:
        """The count of the jobs of a day."""
        ...

    def load_config(self) -> Config:
        """The configuration as it is now, still fit for this instance."""
        ...

    def access(self, ref: RepositoryRef, purpose: TokenPurpose) -> RepositoryAccess:
        """How one purpose reaches a repository."""
        ...


def repository_work(
    instance: SharedWork,
    ref: RepositoryRef,
    daily_jobs: int,
    worker: Worker,
    now: Callable[[], datetime],
) -> RepositoryWork:
    """What `instance` has for the repository `ref`."""
    return RepositoryWork(
        key=repository_key(ref),
        daily_jobs=daily_jobs,
        settings=instance.settings,
        access=partial(instance.access, ref),
        worker=worker,
        starts=instance.starts,
        now=now,
        config_path=instance.config_path,
    )


def attend_shared(
    url: str,
    mode: OffSettings | ListSettings | FixSettings,
    known: SettingsSource,
    work: RepositoryWork,
    say: Say,
    *,
    asked: bool,
    dry_run: bool,
) -> Attended:
    """Decide what is due for the pull request at `url`, and do it.

    `mode` is what its author's settings say, and `known` answers with the
    settings it comes from. `say` prints the pull request's line before a job
    starts. With `asked`, a person wants the job now: whether it is due and the
    daily limit are not looked at, but the job is counted.

    Raises:
        RoundRefusedError: a person asked for what cannot be done.
        The errors of the reads and of `run_round`. A failure of a round that
        started is recorded, and returned.
    """
    if isinstance(mode, OffSettings):
        if asked:
            raise RoundRefusedError(f"{url}: nothing is done with it: {mode.reason}")
        say(LineLabel.SKIPPED, mode.reason)
        return Attended()
    if isinstance(mode, ListSettings):
        return _attend_list(url, known, work, say, asked=asked, dry_run=dry_run)
    tools = _fix_tools(url, work)
    if asked:
        context = read_round_context(url, known, tools.host)
        if context.owner_record is not None:
            raise RoundRefusedError(f"{url}: {begun_by_owner(context.owner_record)}")
        return round_attended(_run_asked(url, tools, dry_run), dry_run=dry_run)
    return _attend_fix(url, known, work, tools, say, dry_run=dry_run)


def _attend_fix(
    url: str,
    known: SettingsSource,
    work: RepositoryWork,
    tools: FixTools,
    say: Say,
    *,
    dry_run: bool,
) -> Attended:
    """Run the round that is due, or apply the end rule."""
    context, decision = examine(url, known, tools.host, work.now)
    if context.owner_record is not None:
        say(LineLabel.SKIPPED, begun_by_owner(context.owner_record))
        return Attended()
    if not decision.run:
        say(*end_or_idle(url, context, decision, tools, dry_run=dry_run))
        return Attended()
    if (
        decision.is_job
        and work.starts.count(work.key) >= work.daily_jobs
        and _needs_model(context, tools.host)
    ):
        say(LineLabel.NO_ROUND, limit_reached(work.daily_jobs, decision.explanation))
        return Attended()
    say(LineLabel.WOULD_RUN if dry_run else LineLabel.RUN, decision.explanation)
    if dry_run:
        return Attended()
    return round_attended(run_due_round(url, tools), dry_run=False)


def _attend_list(
    url: str,
    known: SettingsSource,
    work: RepositoryWork,
    say: Say,
    *,
    asked: bool,
    dry_run: bool,
) -> Attended:
    """Judge the review that is due and list what is real. Never the end rule."""
    access = work.access(TokenPurpose.LIST)
    try:
        situation = read_list_situation(url, known, access.host, work.now, asked=asked)
    except RoundRefusedError as error:
        if asked:
            raise
        # An ordinary answer, as "no round" is for a pull request with fixes.
        say(LineLabel.NO_ROUND, str(error))
        return Attended()
    owner_record = situation.context.owner_record
    if owner_record is not None:
        if asked:
            raise RoundRefusedError(f"{url}: {begun_by_owner(owner_record)}")
        say(LineLabel.SKIPPED, begun_by_owner(owner_record))
        return Attended()
    decision = situation.decision
    may_judge = asked or not (
        decision.step is ListStep.JUDGE
        and work.starts.count(work.key) >= work.daily_jobs
    )
    if not asked:
        if not decision.acts:
            say(LineLabel.NO_ROUND, decision.explanation)
            return Attended()
        if not may_judge and decision.crashed_round is None:
            waiting = limit_reached(work.daily_jobs, decision.explanation)
            say(LineLabel.NO_ROUND, waiting)
            return Attended()
        say(LineLabel.WOULD_LIST if dry_run else LineLabel.LIST, decision.explanation)
        if dry_run:
            return Attended()
    run = run_list(
        url,
        work.settings,
        access.host,
        access.workspace,
        _counting(url, work, JobKind.LIST),
        work.now,
        asked=asked,
        may_judge=may_judge,
        dry_run=dry_run,
    )
    return Attended(render_list_report(run), run.failure)


def _needs_model(context: RoundContext, host: HostPort) -> bool:
    """Whether the due round has a finding to answer, read only at the limit.

    A round without one is only recorded, which lets the pull request end.
    """
    try:
        return bool(unanswered_findings(read_findings(context, host)))
    except FindingError:
        # The round hands it to a person, and calls no model for that.
        return False


def limit_reached(daily_jobs: int, waiting: str) -> str:
    """Why a job that is due does not start."""
    return (
        f"the daily limit of {daily_jobs} jobs for the repository is reached; "
        f"waiting: {waiting}"
    )


def _fix_tools(url: str, work: RepositoryWork) -> FixTools:
    """What this one job is run with: its worker counts it at its first call."""
    access = work.access(TokenPurpose.FIX)
    return FixTools(
        work.settings,
        access.host,
        access.workspace,
        _counting(url, work, JobKind.ROUND),
        work.now,
        work.config_path,
    )


def _counting(url: str, work: RepositoryWork, kind: JobKind) -> CountingWorker:
    """The worker of one job, which writes the job down at its first call."""
    return CountingWorker(work.worker, partial(work.starts.add, work.key, url, kind))


def _run_asked(url: str, tools: FixTools, dry_run: bool) -> RoundRun:
    return run_round(
        url,
        tools.settings,
        tools.host,
        tools.workspace,
        tools.worker,
        tools.now,
        dry_run=dry_run,
        unattended=False,
    )
