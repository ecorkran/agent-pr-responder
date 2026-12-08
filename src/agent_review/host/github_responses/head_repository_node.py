"""The head repository of a pull request."""

from __future__ import annotations

from pydantic import BaseModel

from agent_review.host.port import RepositoryPermission


class HeadRepositoryNode(BaseModel):
    """`headRepository { viewerPermission }`; the permission can be null."""

    viewerPermission: RepositoryPermission | None
