"""Render the round record as a comment body."""

from __future__ import annotations

from collections import Counter

from review_agent.round_record.marker import DETAILS_TAG, ROUND_RECORD_MARKER
from review_agent.round_record.round import Round
from review_agent.round_record.round_record import RoundRecord


def render_round_record(record: RoundRecord) -> str:
    """Return the whole comment body for `record`."""
    summary = [_summary_line(round_) for round_ in record.rounds] or ["No rounds."]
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


def _summary_line(round_: Round) -> str:
    """Summarise a round from its number, state and verdict counts only."""
    counts = Counter(round_.verdicts.values())
    verdicts = ", ".join(f"{verdict} {count}" for verdict, count in counts.items())
    suffix = f" ({verdicts})" if verdicts else ""
    return f"- Round {round_.number}: {round_.state}{suffix}"
