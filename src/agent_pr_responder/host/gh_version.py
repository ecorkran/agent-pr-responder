"""Check that `gh` is new enough to ask Copilot for a review."""

from __future__ import annotations

import re

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.call_kind import READ_CALL
from agent_pr_responder.host.gh_calls import exit_error
from agent_pr_responder.host.gh_runner import GhRunner

# The first release whose `gh pr edit --add-reviewer` takes `@copilot`.
MINIMUM_GH_VERSION = (2, 88)

VERSION_READ = "the gh version"

_VERSION = re.compile(r"gh version (\d+)\.(\d+)")


def check_gh_version(gh: GhRunner) -> None:
    """Raise when `gh --version` is older than the minimum or unreadable.

    Raises:
        HostError: naming both versions, or what `gh` answered.
    """
    result = gh.run(["gh", "--version"])
    if result.returncode != 0:
        raise exit_error(result, VERSION_READ, READ_CALL)
    minimum = ".".join(str(part) for part in MINIMUM_GH_VERSION)
    match = _VERSION.search(result.stdout)
    if match is None:
        raise HostError(
            f"cannot read {VERSION_READ} from {result.stdout.strip()!r}; "
            f"install {minimum} or later, or remove `request_review_from` from the "
            "repository's section"
        )
    if (int(match[1]), int(match[2])) < MINIMUM_GH_VERSION:
        raise HostError(
            f"gh {match[1]}.{match[2]} is too old to ask Copilot for a review; "
            f"install {minimum} or later, or remove `request_review_from` from the "
            "repository's section"
        )
