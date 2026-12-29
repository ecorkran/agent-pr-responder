"""A configured command: a list of arguments, never a shell string."""

from __future__ import annotations

from typing import Annotated

from pydantic import Field

Argument = Annotated[str, Field(min_length=1)]
Command = Annotated[list[Argument], Field(min_length=1)]
