"""The merge-readiness read and the merge call (slice 104 design, D2 and D3)."""

from __future__ import annotations

import logging

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.call_kind import WRITE_CALL
from agent_pr_responder.host.gh_calls import (
    GH_TIMEOUT_SECONDS,
    build_argv,
    exit_error,
    gh_env,
    pull_request_of,
    read_call,
)
from agent_pr_responder.host.github_queries import MERGE_READINESS_QUERY
from agent_pr_responder.host.github_responses import MergeReadinessResponse
from agent_pr_responder.host.port import (
    ChecksState,
    MergeMethod,
    MergeReadiness,
    MergeState,
)
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.target import PullRequestRef

logger = logging.getLogger(__name__)

MERGE_READINESS_READ = "merge readiness"
MERGE_WRITE = "the merge of"


def read_merge_readiness(runner: CommandRunner, ref: PullRequestRef) -> MergeReadiness:
    """Return the merge state and check state of the pull request's head commit.

    Raises:
        HostError: the read failed, the pull request has no commit, or a state
            is not one the port holds.
    """
    argv = build_argv(
        ref.host,
        MERGE_READINESS_QUERY,
        {"owner": ref.owner, "name": ref.repository},
        {"number": ref.number},
    )
    response = read_call(runner, argv, MERGE_READINESS_READ, MergeReadinessResponse)
    pull = pull_request_of(response.data, MERGE_READINESS_READ, ref)
    if not pull.commits.nodes:
        raise HostError(f"{MERGE_READINESS_READ}: the pull request has no commit")
    commit = pull.commits.nodes[0].commit
    rollup = commit.statusCheckRollup
    return MergeReadiness(
        head_sha=commit.oid,
        merge_state=_known(MergeState, pull.mergeStateStatus, "merge state"),
        checks=None
        if rollup is None
        else _known(ChecksState, rollup.state, "check state"),
    )


def merge(
    runner: CommandRunner, ref: PullRequestRef, method: MergeMethod, head_sha: str
) -> None:
    """Merge the pull request with `method`, only if its head is `head_sha`.

    The branch is not deleted and no auto-merge is asked for.

    Raises:
        HostWriteError: `gh` exited non-zero. A runner error (a timeout, a
            command that could not start) is raised as it comes.
    """
    repository = f"{ref.host}/{ref.owner}/{ref.repository}"
    argv = ["gh", "pr", "merge", str(ref.number), "--repo", repository]
    argv += [f"--{method}", "--match-head-commit", head_sha]
    name = f"{MERGE_WRITE} {repository}#{ref.number}"
    result = runner.run(argv, timeout=GH_TIMEOUT_SECONDS, env=gh_env())
    if result.returncode != 0:
        raise exit_error(result, name, WRITE_CALL)
    logger.info("wrote %s", name)


def _known[ValueT: (MergeState, ChecksState)](
    enum: type[ValueT], value: str, what: str
) -> ValueT:
    """Return `value` as a member of `enum`, or fail naming it."""
    try:
        return enum(value)
    except ValueError as error:
        logger.exception("%s: unknown %s %r", MERGE_READINESS_READ, what, value)
        raise HostError(f"{MERGE_READINESS_READ}: unknown {what} {value!r}") from error
