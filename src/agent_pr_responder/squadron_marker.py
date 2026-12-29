"""Recognize the comments Squadron posts inline on a pull request.

The contract is Squadron's `docs/PR-MARKERS.md` (tag `v0.26.0`), section 2, the
thread marker. Only the comment's first line is read (slice 108 design, D1).
"""

from __future__ import annotations

from agent_pr_responder.target import PullRequestRef

THREAD_MARKER_PREFIX = "<!-- squadron-finding:"
_MARKER_CLOSE = "-->"
_REQUIRED_FIELDS = ("sha", "id")


def pull_request_key(ref: PullRequestRef) -> str:
    """Return `host/owner/repository#number`, the marker's name for `ref`."""
    return f"{ref.host}/{ref.owner}/{ref.repository}#{ref.number}"


def is_squadron_comment(body: str, ref: PullRequestRef) -> bool:
    """Whether `body` starts with Squadron's thread marker for `ref` (D1)."""
    line = body.split("\n", 1)[0].strip()
    if not line.startswith(THREAD_MARKER_PREFIX):
        return False
    content = line.removeprefix(THREAD_MARKER_PREFIX).removesuffix(_MARKER_CLOSE)
    tokens = content.split()
    if not tokens or tokens[0].casefold() != pull_request_key(ref).casefold():
        return False
    fields: dict[str, str] = {}
    for token in tokens[1:]:
        name, _, value = token.partition("=")
        fields[name] = value
    return all(fields.get(name) for name in _REQUIRED_FIELDS)
