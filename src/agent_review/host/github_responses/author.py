"""The author of a comment or pull request."""

from __future__ import annotations

from pydantic import BaseModel


class Author(BaseModel):
    """An actor's login. Where it appears it is optional (deleted user)."""

    login: str
