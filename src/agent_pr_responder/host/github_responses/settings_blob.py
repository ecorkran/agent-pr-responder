"""A repository's settings file as GraphQL gives it."""

from __future__ import annotations

from pydantic import BaseModel


class SettingsBlob(BaseModel):
    """`object { ... on Blob }`: without a text it is a directory or binary."""

    text: str | None = None
    isTruncated: bool = False
