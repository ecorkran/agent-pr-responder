"""The text `report` prints (slice 104 design, D8). No I/O."""

from __future__ import annotations

from pathlib import Path

from agent_pr_responder.config import merge_method_hint
from agent_pr_responder.measure import Measure
from agent_pr_responder.report_layout import labelled, listed
from agent_pr_responder.team_settings import team_merge_hint
from agent_pr_responder.terminal_escape import escape_control_characters as escape

NOTHING_REVIEWED = "no pull request was reviewed"


def render_measure_report(measure: Measure, config_path: Path) -> str:
    """Return the whole report: the counts, the share, and what to look at."""
    sections = [_counts(measure)]
    if measure.handed:
        lines = [f"{escape(url)}  {escape(reason)}" for url, reason in measure.handed]
        sections.append(listed("Handed to a person:", lines))
    if measure.unreadable:
        lines = [f"{escape(url)}  {escape(str(e))}" for url, e in measure.unreadable]
        sections.append(listed("Unreadable round records:", lines))
    if measure.sections_without_merge:
        hints = [
            merge_method_hint(section, config_path)
            if measure.opened_since is None
            else team_merge_hint(section)
            for section in measure.sections_without_merge
        ]
        sections.append(listed("Not merging passing pull requests:", hints))
    return "\n\n".join(sections) + "\n"


def _counts(measure: Measure) -> str:
    covers: list[str] = []
    listed_apart: list[str] = []
    if measure.opened_since is not None:
        since = measure.opened_since.isoformat()
        covers = [labelled("Covers", f"pull requests by anyone, opened since {since}")]
        listed_apart = [
            labelled("Listed", f"{measure.listed}  (left to people, not in the share)")
        ]
    return "\n".join(
        [
            *covers,
            labelled("Reviewed", str(measure.reviewed)),
            labelled("Handed", str(measure.handed_to_person)),
            labelled("Ended outside", str(measure.ended_outside)),
            labelled("Ready", str(measure.ready)),
            labelled("Merged", str(measure.merged)),
            labelled("In loop", str(measure.in_loop)),
            labelled("Share", _share(measure)),
            *listed_apart,
        ]
    )


def _share(measure: Measure) -> str:
    share = measure.share
    if share is None:
        return NOTHING_REVIEWED
    reached = measure.handed_to_person + measure.ended_outside
    return f"{share:.1%}  ({reached} of {measure.reviewed} reached a person)"
