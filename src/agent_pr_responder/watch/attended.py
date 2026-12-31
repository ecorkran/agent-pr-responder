"""What working on one pull request came to."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.errors import AgentPrResponderError
from agent_pr_responder.respond_report import render_respond_report
from agent_pr_responder.round import RoundRun


@dataclass(frozen=True)
class Attended:
    """A job's report and its failure; both None when no job was run."""

    report: str | None = None
    failure: AgentPrResponderError | None = None


def round_attended(run: RoundRun, *, dry_run: bool) -> Attended:
    """The report of a round.

    A real round records its failure and carries it; a dry run's is the one its
    preparation carried.
    """
    failure = run.failure
    if failure is None and dry_run and run.prepared is not None:
        failure = run.prepared.failure
    return Attended(render_respond_report(run), failure)
