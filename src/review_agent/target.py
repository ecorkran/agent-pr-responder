"""Parse a pull-request URL into the parts that name the pull request."""

from __future__ import annotations

import re
from dataclasses import dataclass

from review_agent.errors import TargetError

_PULL_REQUEST_URL = re.compile(
    r"https://(?P<host>[A-Za-z0-9][A-Za-z0-9.-]*)"
    r"/(?P<owner>[A-Za-z0-9._-]+)"
    r"/(?P<repository>[A-Za-z0-9._-]+)"
    r"/pull/(?P<number>[0-9]+)"
    r"(?:[^0-9].*)?",
    re.DOTALL,
)


@dataclass(frozen=True)
class PullRequestRef:
    """A pull request named by host, owner, repository and number."""

    host: str
    owner: str
    repository: str
    number: int


def parse_pull_request_url(url: str) -> PullRequestRef:
    """Return the pull request a URL names; anything after the number is ignored.

    Raises:
        TargetError: the string is not a pull-request URL.
    """
    match = _PULL_REQUEST_URL.fullmatch(url)
    if match is None:
        raise TargetError(f"not a pull-request URL: {url!r}")
    return PullRequestRef(
        host=match["host"],
        owner=match["owner"],
        repository=match["repository"],
        number=int(match["number"]),
    )
