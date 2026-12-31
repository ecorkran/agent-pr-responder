"""The one comment of the `list` mode: find it and read it (slice 110, D7)."""

from __future__ import annotations

import logging
import re
from collections.abc import Sequence
from dataclasses import dataclass

from pydantic import ValidationError

from agent_pr_responder.comment_marker import DETAILS_TAG, begins_with_marker
from agent_pr_responder.errors import RoundRecordError
from agent_pr_responder.host.port import PullRequestComment
from agent_pr_responder.listing.list_record import ListRecord
from agent_pr_responder.listing.render_list import JSON_FENCE, LIST_MARKER
from agent_pr_responder.participants import Participants
from agent_pr_responder.validation_message import describe_validation_error

logger = logging.getLogger(__name__)

# The JSON is one line in the last block of its kind: a folded part before it can
# hold no line that begins with a fence.
_JSON_BLOCK = re.compile(
    rf"^{re.escape(JSON_FENCE)}[ \t]*\n(?P<content>[^\n]*)\n```", re.MULTILINE
)
_FIX_HINT = "delete the comment, and the review is judged again"


@dataclass(frozen=True)
class ListComment:
    """The comment on the host, and the record in it."""

    comment: PullRequestComment
    record: ListRecord


def find_list_comment(
    comments: Sequence[PullRequestComment], participants: Participants
) -> ListComment | None:
    """The writer's list comment, or None. Anybody else's is ignored.

    Raises:
        RoundRecordError: there are two, or the one cannot be read.
    """
    own = [
        comment
        for comment in comments
        if begins_with_marker(comment.body, [LIST_MARKER])
        and participants.is_writer(comment)
    ]
    if not own:
        return None
    if len(own) > 1:
        urls = ", ".join(comment.url for comment in own)
        raise RoundRecordError(
            f"more than one list comment by {participants.writer}: {urls}; "
            "delete all but one"
        )
    return ListComment(own[0], _parse(own[0]))


def _parse(comment: PullRequestComment) -> ListRecord:
    body = comment.body.replace("\r\n", "\n")
    blocks = [match["content"] for match in _JSON_BLOCK.finditer(body)]
    if not blocks or DETAILS_TAG not in body:
        raise RoundRecordError(
            f"list comment {comment.url} has no JSON block; {_FIX_HINT}"
        )
    try:
        return ListRecord.model_validate_json(blocks[-1])
    except ValidationError as error:
        logger.exception("cannot read list comment %s", comment.url)
        raise RoundRecordError(
            f"list comment {comment.url} is not valid: "
            f"{describe_validation_error(error)}; {_FIX_HINT}"
        ) from error
