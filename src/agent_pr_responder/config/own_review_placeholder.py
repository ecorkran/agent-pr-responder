"""The `own_review` command and the placeholders replaced in it."""

from __future__ import annotations

import re
from enum import StrEnum
from typing import Annotated

from pydantic import AfterValidator

from agent_pr_responder.config.command import Command

PLACEHOLDER_PATTERN = re.compile(r"\{([^{}]*)\}")


class OwnReviewPlaceholder(StrEnum):
    """Each `{name}` the own review's arguments may hold."""

    WORKTREE = "worktree"
    HEAD = "head"
    CHANGE = "change"


def _check(command: list[str]) -> list[str]:
    """Refuse a placeholder that nothing replaces."""
    allowed = {placeholder.value for placeholder in OwnReviewPlaceholder}
    for argument in command:
        for name in PLACEHOLDER_PATTERN.findall(argument):
            if name not in allowed:
                raise ValueError(
                    f"unknown placeholder {{{name}}}; allowed: "
                    + ", ".join(f"{{{known}}}" for known in sorted(allowed))
                )
    return command


OwnReviewCommand = Annotated[Command, AfterValidator(_check)]
