"""The branch-rules read and the Copilot rule (slice 102 design, D9)."""

import json
from dataclasses import replace
from typing import Any

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.gh_runner import GH_TIMEOUT_SECONDS
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import PullRequest
from tests.support.gh import REF, gh_env, result, rules_argv
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)
from tests.support.workspace_setup import pull_request

RECORDED = "rules-copilot-off.json"
RECORDED_ON = "rules-copilot-on.json"
BASE = "main"


def recorded_rules(**parameters: bool) -> list[dict[str, Any]]:
    """The recorded rules with some of the Copilot rule's parameters changed."""
    rules: list[dict[str, Any]] = json.loads(load_fixture(RECORDED))
    rules[0]["parameters"].update(parameters)
    return rules


def request(base_ref: str = BASE, is_draft: bool = False) -> PullRequest:
    return replace(pull_request("a" * 40, REF), base_ref=base_ref, is_draft=is_draft)


def bring_review(
    stdout: str,
    *,
    base_ref: str = BASE,
    encoded: str = BASE,
    is_draft: bool = False,
    returncode: int = 0,
    stderr: str = "",
) -> bool:
    call = ExpectedCall(rules_argv(encoded), result(stdout, returncode, stderr))
    runner = ReplayingCommandRunner([call])
    host = GitHubHost(runner, PAGE_SIZE)
    answer = host.pushes_bring_review(request(base_ref, is_draft))
    (made,) = runner.calls
    assert made.env == gh_env()
    assert made.timeout == GH_TIMEOUT_SECONDS
    return answer


def test_the_recorded_rule_does_not_review_pushes() -> None:
    assert bring_review(load_fixture(RECORDED)) is False


def test_review_on_push_brings_a_review() -> None:
    assert bring_review(load_fixture(RECORDED_ON)) is True


@pytest.mark.parametrize("drafts_reviewed", [True, False])
def test_a_draft_needs_draft_reviews_too(drafts_reviewed: bool) -> None:
    rules = recorded_rules(
        review_on_push=True, review_draft_pull_requests=drafts_reviewed
    )
    assert bring_review(json.dumps(rules), is_draft=True) is drafts_reviewed


def test_other_rules_without_parameters_are_read() -> None:
    rules = [{"type": "deletion"}, *recorded_rules(review_on_push=True)]
    assert bring_review(json.dumps(rules)) is True


def test_no_rules() -> None:
    assert bring_review("[]") is False


def test_branch_name_keeps_slashes_and_encodes_the_rest() -> None:
    answer = bring_review("[]", base_ref="release/v#1", encoded="release/v%231")
    assert answer is False


@pytest.mark.parametrize(
    ("stdout", "returncode", "problem"),
    [
        ('{"message": "Not Found"}', 1, "exit 1"),
        ('{"message": "Not Found"}', 0, "not a list of rules"),
        ("not json", 0, "not a list of rules"),
        (json.dumps([{"type": "deletion"}] * 100), 0, "100 rules"),
    ],
)
def test_unreadable_rules_say_what_to_set(
    stdout: str, returncode: int, problem: str
) -> None:
    with pytest.raises(HostError, match=f"{problem}.*set `request_review`"):
        bring_review(stdout, returncode=returncode, stderr="gh: Not Found (HTTP 404)")
