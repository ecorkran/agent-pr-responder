import pytest

from agent_pr_responder.terminal_escape import escape_control_characters


@pytest.mark.parametrize(
    ("code_point", "escaped"),
    [
        (0x0000, "\\x00"),
        (0x001B, "\\x1b"),
        (0x001F, "\\x1f"),
        (0x007F, "\\x7f"),
        (0x0080, "\\x80"),
        (0x009F, "\\x9f"),
        (0x061C, "\\u061c"),
        (0x200E, "\\u200e"),
        (0x200F, "\\u200f"),
        (0x202A, "\\u202a"),
        (0x202E, "\\u202e"),
        (0x2066, "\\u2066"),
        (0x2069, "\\u2069"),
        (0x2028, "\\u2028"),
        (0x2029, "\\u2029"),
        (0xD800, "\\ud800"),
        (0xDFFF, "\\udfff"),
    ],
)
def test_escapes_range_ends(code_point: int, escaped: str) -> None:
    assert escape_control_characters(f"a{chr(code_point)}b") == f"a{escaped}b"


@pytest.mark.parametrize("code_point", [0x0A, 0x09, 0x61, 0xE9, 0x2192])
def test_keeps_ordinary_characters(code_point: int) -> None:
    text = chr(code_point)
    assert escape_control_characters(text) == text


def test_line_endings_become_newlines() -> None:
    assert escape_control_characters("a\r\nb\rc") == "a\nb\nc"
