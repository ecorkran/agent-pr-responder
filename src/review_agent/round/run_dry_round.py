"""A round from the refusals to the prepared change, writing nothing (Data Flow)."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from review_agent.errors import RoundRefusedError
from review_agent.findings import unanswered_findings
from review_agent.host.port import HostPort
from review_agent.review_state import read_findings, read_round_context
from review_agent.round.check_round_can_start import check_round_can_start
from review_agent.round.prepare_round import prepare_round
from review_agent.round.round_commands import run_setup
from review_agent.round.round_run import RoundRun
from review_agent.worker import Worker
from review_agent.workspace import Workspace


def run_dry_round(
    url: str, config_path: Path, host: HostPort, workspace: Workspace, worker: Worker
) -> RoundRun:
    """Read, refuse or prepare the round; the worktree is gone when this returns.

    The run lock is held from before the first read until the return.

    Raises:
        RoundRefusedError, the read errors, WorkspaceError (before the worker),
        SetupFailedError. A failure after the worker starts is in `prepared`.
    """
    with workspace.run_lock() as lock:
        context = read_round_context(url, config_path, host)
        # The refusal comes before the review threads are read.
        crashed = check_round_can_start(
            context.repository,
            context.operator,
            context.pull_request,
            context.round_record,
            datetime.now(UTC),
        )
        if crashed is not None:
            raise RoundRefusedError(
                f"round {crashed.number} of {context.pull_request.url} "
                "is still recorded as started"
            )
        selection = read_findings(context, host)
        findings = tuple(unanswered_findings(selection))
        setup, prepared = None, None
        if findings:
            with workspace.open_worktree(context.pull_request, lock) as worktree:
                setup = run_setup(worktree, context.repository)
                prepared = prepare_round(findings, context.repository, worktree, worker)
        return RoundRun(
            context=context,
            selection=selection,
            findings=findings,
            review=None,
            setup=setup,
            prepared=prepared,
            written=None,
            failure=None,
            review_request=None,
        )
