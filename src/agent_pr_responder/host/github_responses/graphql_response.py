"""The envelope of every GraphQL response."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.graphql_error import GraphQLError


class GraphQLResponse[DataT](BaseModel):
    """`data` and an optional `errors` array."""

    data: DataT | None = None
    errors: list[GraphQLError] | None = None
