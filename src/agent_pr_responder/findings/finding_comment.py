"""A finding's comment with its trust flag."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.host.port import ThreadComment


@dataclass(frozen=True)
class FindingComment:
    """A comment; `trusted` when its author is an allowed reviewer or the operator."""

    comment: ThreadComment
    trusted: bool
