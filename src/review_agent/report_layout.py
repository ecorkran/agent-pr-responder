"""The two line forms of the reports. No I/O."""

from __future__ import annotations

from collections.abc import Sequence

LABEL_WIDTH = 14
LIST_INDENT = "  "


def labelled(label: str, value: str) -> str:
    """`value` in the column after `label`."""
    return f"{label:<{LABEL_WIDTH}}{value}".rstrip()


def listed(heading: str, lines: Sequence[str]) -> str:
    """`heading`, then each line indented under it."""
    return "\n".join([heading, *(LIST_INDENT + line for line in lines)])
