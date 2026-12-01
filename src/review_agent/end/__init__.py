"""The end rule: whether a pull request's loop is over, and how it ends."""

from review_agent.end.check_loop_ended import check_loop_ended
from review_agent.end.decide_end import (
    EndDecision,
    EndKind,
    answered_threads,
    decide_end,
)

__all__ = [
    "EndDecision",
    "EndKind",
    "answered_threads",
    "check_loop_ended",
    "decide_end",
]
