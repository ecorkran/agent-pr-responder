"""The kinds of write a round makes."""

from __future__ import annotations

from enum import StrEnum


class WriteKind(StrEnum):
    """One line of what a round did; the report renders each."""

    ROUND_STARTED = "round_started"
    PUSH = "push"
    REPLIES = "replies"
    # The request, or the decision to make none.
    REVIEW_DECISION = "review_decision"
    ROUND_FINISHED = "round_finished"
    HANDED_TO_PERSON = "handed_to_person"
