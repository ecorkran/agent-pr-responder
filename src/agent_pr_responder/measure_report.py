"""The text `report` prints (slice 104 design, D8). No I/O."""

from __future__ import annotations

from pathlib import Path

from agent_pr_responder.config import merge_method_hint
from agent_pr_responder.measure import Measure
from agent_pr_responder.report_layout import labelled, listed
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
            for section in measure.sections_without_merge
        ]
        sections.append(listed("Not merging passing pull requests:", hints))
    return "\n\n".join(sections) + "\n"


def _counts(measure: Measure) -> str:
    return "\n".join(
        [
            labelled("Reviewed", str(measure.reviewed)),
            labelled("Handed", str(measure.handed_to_person)),
            labelled("Ended outside", str(measure.ended_outside)),
            labelled("Ready", str(measure.ready)),
            labelled("Merged", str(measure.merged)),
            labelled("In loop", str(measure.in_loop)),
            labelled("Share", _share(measure)),
        ]
    )


def _share(measure: Measure) -> str:
    share = measure.share
    if share is None:
        return NOTHING_REVIEWED
    reached = measure.handed_to_person + measure.ended_outside
    return f"{share:.1%}  ({reached} of {measure.reviewed} reached a person)"
