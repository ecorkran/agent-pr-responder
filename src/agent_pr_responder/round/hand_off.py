"""Record a failed round as handed to a person (slice 102 design, D8)."""

from __future__ import annotations

import logging

from agent_pr_responder.errors import AgentPrResponderError
from agent_pr_responder.round.hand_off_reason import hand_off_reason
from agent_pr_responder.round.real_run import RealRun
from agent_pr_responder.round.write_kind import WriteKind
from agent_pr_responder.round_record import Round, RoundState
from agent_pr_responder.workspace import Workspace

logger = logging.getLogger(__name__)


def record_hand_off(
    real: RealRun, started: Round, error: AgentPrResponderError, workspace: Workspace
) -> None:
    """Write the round as handed to a person because of `error`, once.

    A round the record already holds as started keeps its verdicts and
    `head_after`; before that write it has none. A round that has its last
    state, or whose hand-off already failed, is not written again. A hand-off
    that cannot be written is put in `real.written` and not raised.
    """
    written = real.written
    kept = started if written.round is None else written.round
    if kept.state is not RoundState.STARTED or written.record_error is not None:
        return
    reason = hand_off_reason(error, workspace.state_dir, workspace.home)
    handed = kept.model_copy(
        update={"state": RoundState.HANDED_TO_PERSON, "reason": reason}
    )
    try:
        real.writer.write(handed)
    except AgentPrResponderError as write_error:
        # The caller carries the round's own error; the report names this one.
        logger.exception("the hand-off of round %d was not written", handed.number)
        written.record_error = write_error
        return
    written.wrote_record(handed, real.writer.comment_url)
    written.hand_off_reason = reason
    written.writes.append(WriteKind.HANDED_TO_PERSON)
