"""The pull request of the threads query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.connection import Connection
from agent_pr_responder.host.github_responses.thread_node import ThreadNode


class ThreadsPullRequest(BaseModel):
    """`pullRequest { reviewThreads }`."""

    reviewThreads: Connection[ThreadNode]
