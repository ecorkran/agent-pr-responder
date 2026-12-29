"""The branch-rules read and the Copilot review rule (slice 102 design, D9)."""

from __future__ import annotations

import logging
from collections.abc import Sequence
from urllib.parse import quote

from pydantic import TypeAdapter, ValidationError

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.github_responses import BranchRuleNode
from agent_pr_responder.process import CommandResult
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.validation_message import describe_validation_error

logger = logging.getLogger(__name__)

RULES_PAGE_SIZE = 100
COPILOT_RULE_TYPE = "copilot_code_review"
REVIEW_ON_PUSH = "review_on_push"
REVIEW_DRAFT_PULL_REQUESTS = "review_draft_pull_requests"

RULES_READ = "branch rules"
# Every failure of this read ends with the way around it.
REMEDY = "set `request_review` in the repository's section instead"

_RULES = TypeAdapter(list[BranchRuleNode])


def build_rest_argv(host: str, path: str) -> list[str]:
    """Return the argv of one `gh api` REST read."""
    return ["gh", "api", f"--hostname={host}", path]


def rules_path(ref: PullRequestRef, branch: str) -> str:
    """The path of the active rules of `branch`, one full page of them."""
    # The `/` of a branch name separates path segments; everything else is encoded.
    encoded = "/".join(quote(segment, safe="") for segment in branch.split("/"))
    return (
        f"repos/{ref.owner}/{ref.repository}/rules/branches/{encoded}"
        f"?per_page={RULES_PAGE_SIZE}"
    )


def read_rules_response(result: CommandResult) -> list[BranchRuleNode]:
    """Check a rules read and return every rule.

    Raises:
        HostError: `gh` failed, the output is not a list of rules, or the page
            is full, so a rule may be missing.
    """
    if result.returncode != 0:
        raise HostError(
            f"gh failed reading {RULES_READ} (exit {result.returncode}): "
            f"{' '.join(result.stderr.split())}; {REMEDY}"
        )
    try:
        rules = _RULES.validate_json(result.stdout)
    except ValidationError as error:
        logger.exception("%s: response is not a list of rules", RULES_READ)
        raise HostError(
            f"{RULES_READ}: response is not a list of rules: "
            f"{describe_validation_error(error)}; {REMEDY}"
        ) from error
    if len(rules) >= RULES_PAGE_SIZE:
        raise HostError(
            f"{RULES_READ}: {len(rules)} rules fill the page, so some may be "
            f"missing; {REMEDY}"
        )
    return rules


def copilot_reviews_pushes(rules: Sequence[BranchRuleNode], is_draft: bool) -> bool:
    """Whether a rule has Copilot review each push to this pull request."""
    needed = [REVIEW_ON_PUSH]
    if is_draft:
        needed.append(REVIEW_DRAFT_PULL_REQUESTS)
    return any(
        rule.type == COPILOT_RULE_TYPE
        and rule.parameters is not None
        and all(rule.parameters.get(name) is True for name in needed)
        for rule in rules
    )
