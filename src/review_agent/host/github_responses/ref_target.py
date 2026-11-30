"""What a ref points at."""

from __future__ import annotations

from pydantic import BaseModel


class RefTarget(BaseModel):
    """`target { oid }`."""

    oid: str
