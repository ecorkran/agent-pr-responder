"""An object a mutation wrote."""

from __future__ import annotations

from pydantic import BaseModel


class IdNode(BaseModel):
    """`{ id }`."""

    id: str
