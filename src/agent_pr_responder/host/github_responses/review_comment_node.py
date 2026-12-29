"""The one field read of a review's comment."""

from __future__ import annotations

from pydantic import BaseModel


class ReviewCommentNode(BaseModel):
    """`{ body }`."""

    body: str
