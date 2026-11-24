"""Make host text safe to print to a terminal."""

from __future__ import annotations

import re

# Inclusive code-point ranges printed as visible escapes: C0 controls except
# tab and newline, DEL and C1 controls, the Arabic letter mark, the
# left-to-right and right-to-left marks, the line and paragraph separators,
# the bidirectional embeddings, overrides and isolates, and lone surrogates
# (which cannot be written as UTF-8).
ESCAPED_RANGES = (
    (0x0000, 0x0008),
    (0x000B, 0x001F),
    (0x007F, 0x009F),
    (0x061C, 0x061C),
    (0x200E, 0x200F),
    (0x2028, 0x2029),
    (0x202A, 0x202E),
    (0x2066, 0x2069),
    (0xD800, 0xDFFF),
)
_LAST_BYTE_CODE_POINT = 0xFF
_ESCAPED = re.compile(
    "["
    + "".join(f"\\u{first:04x}-\\u{last:04x}" for first, last in ESCAPED_RANGES)
    + "]"
)


def escape_control_characters(text: str) -> str:
    """Normalise line endings, then replace each escaped character with ASCII.

    A character below U+0100 becomes a backslash, `x` and two hex digits; any
    other becomes a backslash, `u` and four hex digits.
    """
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    return _ESCAPED.sub(_escape, normalised)


def _escape(match: re.Match[str]) -> str:
    """Return the visible ASCII escape of one character."""
    code_point = ord(match.group())
    if code_point <= _LAST_BYTE_CODE_POINT:
        return f"\\x{code_point:02x}"
    return f"\\u{code_point:04x}"
