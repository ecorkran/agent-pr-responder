"""Parse a pull-request URL into the parts that name the pull request."""

from __future__ import annotations

import re
from dataclasses import dataclass

from agent_pr_responder.errors import TargetError

_PULL_REQUEST_URL = re.compile(
    r"https://(?P<host>[A-Za-z0-9][A-Za-z0-9.-]*)"
    r"/(?P<owner>[A-Za-z0-9._-]+)"
    r"/(?P<repository>[A-Za-z0-9._-]+)"
    r"/pull/(?P<number>[0-9]+)"
    r"(?:[^0-9].*)?",
    re.DOTALL,
)

_DOT_COMPONENTS = frozenset({".", ".."})


@dataclass(frozen=True)
class RepositoryRef:
    """A repository named by host, owner and name."""

    host: str
    owner: str
    repository: str


@dataclass(frozen=True)
class PullRequestRef(RepositoryRef):
    """A pull request named by its repository and number."""

    number: int


def parse_pull_request_url(url: str) -> PullRequestRef:
    """Return the pull request a URL names; anything after the number is ignored.

    Raises:
        TargetError: the string is not a pull-request URL, or its owner or
            repository is `.` or `..`, which would name a path outside its own.
    """
    match = _PULL_REQUEST_URL.fullmatch(url)
    if match is None:
        raise TargetError(f"not a pull-request URL: {url!r}")
    for part in ("owner", "repository"):
        if match[part] in _DOT_COMPONENTS:
            raise TargetError(f"{part} {match[part]!r} is not allowed: {url!r}")
    return PullRequestRef(
        host=match["host"],
        owner=match["owner"],
        repository=match["repository"],
        number=int(match["number"]),
    )


def clone_url(ref: RepositoryRef) -> str:
    """The HTTPS URL agent-pr-responder clones a pull request's repository from."""
    return f"https://{ref.host}/{ref.owner}/{ref.repository}.git"
