"""Page info of a paged connection."""

from __future__ import annotations

from pydantic import BaseModel


class PageInfo(BaseModel):
    """`pageInfo`; `endCursor` is null at the end, and absent inside a thread."""

    hasNextPage: bool
    endCursor: str | None = None
