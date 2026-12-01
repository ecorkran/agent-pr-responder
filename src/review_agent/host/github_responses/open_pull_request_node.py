"""One of the viewer's open pull requests."""

from __future__ import annotations

from pydantic import BaseModel


class OpenPullRequestNode(BaseModel):
    """`{ url }`."""

    url: str
