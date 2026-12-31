"""Expected `gh` calls for GitHubHost tests."""

from __future__ import annotations

import json
import os

from agent_pr_responder.host import github_queries
from agent_pr_responder.process import GH_ENV_OVERRIDES, CommandResult
from agent_pr_responder.target import PullRequestRef
from tests.support.replaying_runner import ExpectedCall, load_fixture

REF = PullRequestRef("github.com", "cli", "cli", 15081)


def result(stdout: str, returncode: int = 0, stderr: str = "") -> CommandResult:
    """Return a `gh` result."""
    return CommandResult(returncode, stdout, stderr)


def gh_env() -> dict[str, str]:
    """The environment of a `gh` call signed in by the process's environment."""
    return {**os.environ, **GH_ENV_OVERRIDES}


def viewer_argv(host: str = "github.com") -> list[str]:
    """The argv of the viewer read."""
    return [
        "gh", "api", "graphql", f"--hostname={host}",
        "-f", f"query={github_queries.VIEWER_QUERY}",
    ]  # fmt: skip


def open_pull_requests_argv(
    page_size: int, cursor: str | None = None, host: str = "github.com"
) -> list[str]:
    """The argv of one page of the open pull requests read."""
    argv = [
        "gh", "api", "graphql", f"--hostname={host}",
        "-f", f"query={github_queries.OPEN_PULL_REQUESTS_QUERY}",
    ]  # fmt: skip
    if cursor is not None:
        argv += ["-f", f"cursor={cursor}"]
    return argv + ["-F", f"pageSize={page_size}"]


def authored_pull_requests_argv(
    page_size: int,
    cursor: str | None = None,
    owner: str = "example-owner",
    name: str = "example-repo-1",
    author: str = "operator-login",
    host: str = "github.com",
) -> list[str]:
    """The argv of one page of the authored pull requests read."""
    argv = [
        "gh", "api", "graphql", f"--hostname={host}",
        "-f", f"query={github_queries.AUTHORED_PULL_REQUESTS_QUERY}",
        "-f", f"searchQuery=repo:{owner}/{name} is:pr author:{author}",
    ]  # fmt: skip
    if cursor is not None:
        argv += ["-f", f"cursor={cursor}"]
    return argv + ["-F", f"pageSize={page_size}"]


def pull_request_argv(ref: PullRequestRef = REF) -> list[str]:
    """The argv of the pull-request read."""
    return [
        "gh", "api", "graphql", f"--hostname={ref.host}",
        "-f", f"query={github_queries.PULL_REQUEST_QUERY}",
        "-f", f"owner={ref.owner}", "-f", f"name={ref.repository}",
        "-F", f"number={ref.number}",
    ]  # fmt: skip


def list_argv(
    query: str, page_size: int, cursor: str | None = None, ref: PullRequestRef = REF
) -> list[str]:
    """The argv of one page of a list read."""
    argv = [
        "gh", "api", "graphql", f"--hostname={ref.host}", "-f", f"query={query}",
        "-f", f"owner={ref.owner}", "-f", f"name={ref.repository}",
    ]  # fmt: skip
    if cursor is not None:
        argv += ["-f", f"cursor={cursor}"]
    return argv + ["-F", f"number={ref.number}", "-F", f"pageSize={page_size}"]


def threads_argv(page_size: int, cursor: str | None = None) -> list[str]:
    """The argv of one page of the threads read."""
    return list_argv(github_queries.REVIEW_THREADS_QUERY, page_size, cursor)


def comments_argv(page_size: int, cursor: str | None = None) -> list[str]:
    """The argv of one page of the comments read."""
    return list_argv(github_queries.COMMENTS_QUERY, page_size, cursor)


def recorded_calls(page_size: int = 100) -> list[ExpectedCall]:
    """The four reads of `read_review_state` on the recorded fixtures."""
    return [
        ExpectedCall(viewer_argv(), result(load_fixture("viewer.json"))),
        ExpectedCall(pull_request_argv(), result(load_fixture("pull-request.json"))),
        ExpectedCall(comments_argv(page_size), result(load_fixture("comments.json"))),
        ExpectedCall(threads_argv(page_size), result(load_fixture("threads.json"))),
    ]


def reviews_argv(page_size: int, cursor: str | None = None) -> list[str]:
    """The argv of one page of the reviews read."""
    return list_argv(github_queries.REVIEWS_QUERY, page_size, cursor)


def branch_head_argv(branch: str, ref: PullRequestRef = REF) -> list[str]:
    """The argv of the branch-head read."""
    return [
        "gh", "api", "graphql", f"--hostname={ref.host}",
        "-f", f"query={github_queries.BRANCH_HEAD_QUERY}",
        "-f", f"owner={ref.owner}", "-f", f"name={ref.repository}",
        "-f", f"qualifiedName=refs/heads/{branch}",
    ]  # fmt: skip


def mutation_argv(
    mutation: str, fields: dict[str, str], ref: PullRequestRef = REF
) -> list[str]:
    """The argv of one mutation: every variable a string, passed by `-f`."""
    argv = [
        "gh", "api", "graphql", f"--hostname={ref.host}", "-f", f"query={mutation}",
    ]  # fmt: skip
    for name, value in fields.items():
        argv += ["-f", f"{name}={value}"]
    return argv


def review_request_argv(reviewer: str, ref: PullRequestRef = REF) -> list[str]:
    """The argv of the review request."""
    return [
        "gh", "pr", "edit", str(ref.number),
        "--repo", f"{ref.host}/{ref.owner}/{ref.repository}",
        "--add-reviewer", reviewer,
    ]  # fmt: skip


def latest_review_request_call(
    event_id: str | None, ref: PullRequestRef = REF
) -> ExpectedCall:
    """The read of the newest review-request event, answering `event_id`."""
    argv = [
        "gh", "api", "graphql", f"--hostname={ref.host}",
        "-f", f"query={github_queries.LATEST_REVIEW_REQUEST_QUERY}",
        "-f", f"owner={ref.owner}", "-f", f"name={ref.repository}",
        "-F", f"number={ref.number}",
    ]  # fmt: skip
    nodes = [] if event_id is None else [{"id": event_id}]
    pull = {"timelineItems": {"nodes": nodes}}
    body = json.dumps({"data": {"repository": {"pullRequest": pull}}})
    return ExpectedCall(argv, result(body))


def rules_argv(encoded_branch: str, ref: PullRequestRef = REF) -> list[str]:
    """The argv of the branch-rules read, with the branch as the path holds it."""
    return [
        "gh", "api", f"--hostname={ref.host}",
        f"repos/{ref.owner}/{ref.repository}/rules/branches/{encoded_branch}"
        "?per_page=100",
    ]  # fmt: skip


def merge_readiness_argv(ref: PullRequestRef = REF) -> list[str]:
    """The argv of the merge-readiness read."""
    return [
        "gh", "api", "graphql", f"--hostname={ref.host}",
        "-f", f"query={github_queries.MERGE_READINESS_QUERY}",
        "-f", f"owner={ref.owner}", "-f", f"name={ref.repository}",
        "-F", f"number={ref.number}",
    ]  # fmt: skip


def merge_argv(method: str, head_sha: str, ref: PullRequestRef = REF) -> list[str]:
    """The argv of the merge."""
    return [
        "gh", "pr", "merge", str(ref.number),
        "--repo", f"{ref.host}/{ref.owner}/{ref.repository}",
        f"--{method}", "--match-head-commit", head_sha,
    ]  # fmt: skip
