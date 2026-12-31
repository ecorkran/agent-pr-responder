"""Say which keys of a TOML file are wrong."""

from __future__ import annotations

import re

from pydantic import ValidationError

_BARE_KEY = re.compile(r"[A-Za-z0-9_-]+")


def describe_toml_error(error: ValidationError) -> str:
    """Name each failing key in TOML form with its message.

    What concerns the whole file has no key of its own; its message names one.
    """
    return "; ".join(
        f"{_toml_key(detail['loc'])}: {detail['msg']}"
        if detail["loc"]
        else detail["msg"]
        for detail in error.errors()
    )


def _toml_key(location: tuple[int | str, ...]) -> str:
    """Render a Pydantic location as a dotted TOML key."""
    text = ""
    for part in location:
        if isinstance(part, int):
            text += f"[{part}]"
            continue
        segment = part if _BARE_KEY.fullmatch(part) else f'"{part}"'
        text += f".{segment}" if text else segment
    return text
