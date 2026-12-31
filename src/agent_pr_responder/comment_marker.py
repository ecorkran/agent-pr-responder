"""How the agent knows the comments it keeps a record in."""

from __future__ import annotations

from collections.abc import Collection

DETAILS_TAG = "<details>"


def begins_with_marker(body: str, markers: Collection[str]) -> bool:
    """Whether the comment's first line that is not blank is one of `markers`."""
    for line in body.splitlines():
        if line.strip():
            return line.strip() in markers
    return False
