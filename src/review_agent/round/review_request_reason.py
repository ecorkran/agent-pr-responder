"""Why a review is or is not requested."""

from __future__ import annotations

from enum import StrEnum


class ReviewRequestReason(StrEnum):
    """One value per row of D9, in its order; the value is the report's text."""

    NO_REVIEWER = "`request_review_from` is not set"
    TURNED_OFF = "`request_review` is false"
    LAST_ROUND = "this is the last round"
    NEEDS_PERSON = "a verdict needs a person"
    NOTHING_PUSHED = "nothing was pushed"
    TURNED_ON = "`request_review` is true"
    PUSH_BRINGS_REVIEW = "a push already brings a review"
    BY_DEFAULT = "the change needs a review"
