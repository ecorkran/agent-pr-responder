"""The watcher's line for a pull request the end rule was applied to (D6)."""

from __future__ import annotations

from pathlib import Path

from agent_pr_responder.end import EndKind, EndRun
from agent_pr_responder.end_report import ready_hint_suffix
from agent_pr_responder.round_record import Outcome, OutcomeResult
from agent_pr_responder.watch.line_labels import LineLabel


def end_line(run: EndRun, config_path: Path) -> tuple[LineLabel, str]:
    """The label and text for a run; the watcher escapes the text and adds the URL.

    A wait is `waiting` with its reason. Anything else is `end`, or `would end`
    in a dry run, which reads and writes nothing.
    """
    if run.decision.kind is EndKind.WAIT:
        return LineLabel.WAITING, run.decision.reason
    head = run.context.pull_request.head_sha
    if run.dry_run:
        return LineLabel.WOULD_END, _would(run, head, config_path)
    outcome = run.outcome
    if outcome is None:
        # The rule writes an outcome for every decision but a wait, which
        # returned above; a run without one is a bug, not a line to print.
        raise ValueError("an end run that is not a wait or a dry run has an outcome")
    return LineLabel.END, _did(run, outcome, head, config_path)


def _would(run: EndRun, head: str, config_path: Path) -> str:
    if run.decision.kind is EndKind.HAND_OFF:
        return f"handed to a person ({run.decision.reason})"
    method = run.context.repository.merge_by
    if method is None:
        return f"ready at {head}{ready_hint_suffix(run, config_path)}"
    return f"merge ({method}) at {head}"


def _did(run: EndRun, outcome: Outcome, head: str, config_path: Path) -> str:
    match outcome.result:
        case OutcomeResult.MERGED:
            return f"merged at {head}"
        case OutcomeResult.READY:
            return f"ready at {head}{ready_hint_suffix(run, config_path)}"
        case OutcomeResult.HANDED_TO_PERSON:
            return f"handed to a person ({outcome.reason})"
        case OutcomeResult.MERGING:
            # `merging` is the step before `merged` or a hand-off, never the end.
            raise ValueError("an end run never ends on merging")
