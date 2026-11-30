"""A round from the refusals to the prepared change, writing nothing (Data Flow)."""

from __future__ import annotations

from pathlib import Path

from review_agent.findings import unanswered_findings
from review_agent.host.port import HostPort
from review_agent.review_state import read_review_state
from review_agent.round.check_round_can_start import check_round_can_start
from review_agent.round.dry_round import DryRound
from review_agent.round.prepare_round import prepare_round
from review_agent.round.round_commands import run_setup
from review_agent.worker import Worker
from review_agent.workspace import Workspace


def run_dry_round(
    url: str, config_path: Path, host: HostPort, workspace: Workspace, worker: Worker
) -> DryRound:
    """Read, refuse or prepare the round; the worktree is gone when this returns.

    The run lock is held from before the first read until the return.

    Raises:
        RoundRefusedError, the read errors, WorkspaceError (before the worker),
        SetupFailedError. A failure after the worker starts is in `prepared`.
    """
    with workspace.run_lock() as lock:
        state = read_review_state(
            url, config_path, host, before_findings=check_round_can_start
        )
        findings = tuple(unanswered_findings(state.selection))
        if not findings:
            return DryRound(state=state, findings=(), setup=None, prepared=None)
        with workspace.open_worktree(state.pull_request, lock) as worktree:
            setup = run_setup(worktree, state.repository)
            prepared = prepare_round(findings, state.repository, worktree, worker)
        return DryRound(state=state, findings=findings, setup=setup, prepared=prepared)
