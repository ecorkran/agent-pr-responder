"""The author of a comment or pull request."""

from __future__ import annotations

from pydantic import BaseModel, Field

# What GraphQL calls an app's account. A person's is `User`.
BOT_TYPE = "Bot"


class Author(BaseModel):
    """An actor's login and type. Where it appears it is optional (deleted user).

    An app's login is its slug, without the `[bot]` shown elsewhere.
    """

    login: str
    type_name: str = Field(alias="__typename")

    @property
    def is_bot(self) -> bool:
        """Whether the actor is an app."""
        return self.type_name == BOT_TYPE
