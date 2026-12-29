"""The check state of a commit."""

from __future__ import annotations

from pydantic import BaseModel


class StatusCheckRollup(BaseModel):
    """`statusCheckRollup { state }`; the state is checked when it is mapped."""

    state: str
