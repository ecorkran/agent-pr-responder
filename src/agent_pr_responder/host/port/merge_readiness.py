"""What the host says about merging a pull request now."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.host.port.checks_state import ChecksState
from agent_pr_responder.host.port.merge_state import MergeState


@dataclass(frozen=True)
class MergeReadiness:
    """The merge state and the check state of a pull request's head commit."""

    # The commit the check state belongs to.
    head_sha: str
    merge_state: MergeState
    # None: the commit has no check state.
    checks: ChecksState | None
