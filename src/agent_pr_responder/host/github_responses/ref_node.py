"""A ref of a repository."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.ref_target import RefTarget


class RefNode(BaseModel):
    """`ref { target }`."""

    target: RefTarget
