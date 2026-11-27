"""The placeholders replaced in the `own_review` command."""

from __future__ import annotations

import re
from enum import StrEnum

PLACEHOLDER_PATTERN = re.compile(r"\{([^{}]*)\}")


class OwnReviewPlaceholder(StrEnum):
    """Each `{name}` the own review's arguments may hold."""

    WORKTREE = "worktree"
    HEAD = "head"
    CHANGE = "change"
