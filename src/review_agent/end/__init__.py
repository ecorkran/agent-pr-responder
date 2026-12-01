"""The end rule: whether a pull request's loop is over, and how it ends."""

from review_agent.end.check_loop_ended import check_loop_ended
from review_agent.end.decide_end import (
    EndDecision,
    EndKind,
    answered_threads,
    decide_end,
)
from review_agent.end.end_pull_request import (
    MERGE_ACCEPTED_REASON,
    EndRun,
    end_pull_request,
    merge_not_confirmed_reason,
)

__all__ = [
    "MERGE_ACCEPTED_REASON",
    "EndDecision",
    "EndKind",
    "EndRun",
    "answered_threads",
    "check_loop_ended",
    "decide_end",
    "end_pull_request",
    "merge_not_confirmed_reason",
]
