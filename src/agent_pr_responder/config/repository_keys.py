"""The `host/owner/name` keys of a table of repositories."""

from __future__ import annotations

from typing import cast

KEY_PARTS = 3


def check_repository_keys(value: object, table_name: str) -> object:
    """Return `value` when it is a table whose every key names one repository.

    Keys are checked as written, so an error names what the person wrote.

    Raises:
        ValueError: it is no table, a key is malformed, or two keys differ in
            letter case only. The message names the key under `table_name`.
    """
    if not isinstance(value, dict):
        raise ValueError(f"{table_name} must be a table")
    table = cast(dict[object, object], value)
    originals: dict[str, str] = {}
    for key in table:
        key_text = str(key)
        parts = key_text.split("/")
        if len(parts) != KEY_PARTS or not all(parts):
            raise ValueError(f'{table_name}."{key_text}" must be "host/owner/name"')
        lower = key_text.lower()
        if lower in originals:
            raise ValueError(
                f'{table_name}."{originals[lower]}" and '
                f'{table_name}."{key_text}" name the same repository'
            )
        originals[lower] = key_text
    return table


def lowercase_keys[SectionT](sections: dict[str, SectionT]) -> dict[str, SectionT]:
    """The sections by lowercased key, once they are validated as written."""
    return {key.lower(): section for key, section in sections.items()}
