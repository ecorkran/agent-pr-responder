"""The `merge_method` value that turns merging off for one repository."""

from __future__ import annotations

from enum import StrEnum


class MergeOff(StrEnum):
    """A section's `merge_method = "none"`: the agent may not merge there.

    It exists so a section can refuse the file's top-level `merge_method`.
    """

    NONE = "none"
