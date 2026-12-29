"""Parse a round-record comment."""

from __future__ import annotations

import logging
import re

from pydantic import ValidationError

from agent_pr_responder.errors import RoundRecordError
from agent_pr_responder.host.port import PullRequestComment
from agent_pr_responder.round_record.marker import DETAILS_TAG
from agent_pr_responder.round_record.round_record import RoundRecord
from agent_pr_responder.validation_message import describe_validation_error

logger = logging.getLogger(__name__)

_FENCED_BLOCK = re.compile(
    r"^[ \t]*```[^\n]*\n(?P<content>.*?)\n[ \t]*```", re.DOTALL | re.MULTILINE
)
_FIX_HINT = "correct the JSON or delete the comment"


def parse_round_record(comment: PullRequestComment) -> RoundRecord:
    """Parse the record in the first fenced block after the `<details>` tag.

    Raises:
        RoundRecordError: no block, or the block is not a valid record.
    """
    body = comment.body.replace("\r\n", "\n")
    start = body.find(DETAILS_TAG)
    match = None if start < 0 else _FENCED_BLOCK.search(body, start)
    if match is None:
        raise RoundRecordError(
            f"round record {comment.url} has no fenced block after {DETAILS_TAG}; "
            f"{_FIX_HINT}"
        )
    try:
        return RoundRecord.model_validate_json(match["content"])
    except ValidationError as error:
        logger.exception("cannot read round record %s", comment.url)
        raise RoundRecordError(
            f"round record {comment.url} is not valid: "
            f"{describe_validation_error(error)}; {_FIX_HINT}"
        ) from error
