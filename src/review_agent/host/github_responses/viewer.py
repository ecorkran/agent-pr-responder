"""The signed-in user."""

from __future__ import annotations

from pydantic import BaseModel


class Viewer(BaseModel):
    """The `viewer` object."""

    login: str
