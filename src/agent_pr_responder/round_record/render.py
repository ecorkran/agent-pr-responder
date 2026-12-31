"""Render the round record as a comment body."""

from __future__ import annotations

from collections import Counter

from agent_pr_responder.comment_marker import DETAILS_TAG
from agent_pr_responder.round_record.marker import ROUND_RECORD_MARKER
from agent_pr_responder.round_record.round import Round
from agent_pr_responder.round_record.round_record import RoundRecord


def render_round_record(record: RoundRecord) -> str:
    """Return the whole comment body for `record`."""
    summary = [line for round_ in record.rounds for line in _summary_lines(round_)] or [
        "No rounds."
    ]
    return "\n".join(
        [
            ROUND_RECORD_MARKER,
            "",
            *summary,
            "",
            DETAILS_TAG,
            "<summary>Round record</summary>",
            "",
            "```json",
            record.model_dump_json(),
            "```",
            "",
            "</details>",
            "",
        ]
    )


def _summary_lines(round_: Round) -> list[str]:
    """Summarise a round from its number, state, verdict counts and outcome result.

    Never from a reason: reasons hold host text (slice 104, D4).
    """
    counts = Counter(round_.verdicts.values())
    verdicts = ", ".join(f"{verdict} {count}" for verdict, count in counts.items())
    suffix = f" ({verdicts})" if verdicts else ""
    lines = [f"- Round {round_.number}: {round_.state}{suffix}"]
    if round_.outcome is not None:
        lines.append(f"- Round {round_.number} outcome: {round_.outcome.result}")
    return lines
