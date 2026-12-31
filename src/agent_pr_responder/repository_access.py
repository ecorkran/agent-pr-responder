"""How an instance reaches one repository."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.host.port import HostPort
from agent_pr_responder.workspace import Workspace


@dataclass(frozen=True)
class RepositoryAccess:
    """One repository as one purpose reaches it: both sides use the same token."""

    host: HostPort
    workspace: Workspace
