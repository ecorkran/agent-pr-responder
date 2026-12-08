"""One entry of a GraphQL `errors` array."""

from __future__ import annotations

from pydantic import BaseModel


class GraphQLError(BaseModel):
    """A GraphQL error; only its message is read."""

    message: str
