"""The merge-readiness read and the merge, through the replaying runner."""

import json

import pytest

from agent_pr_responder.errors import CommandTimedOutError, HostError, HostWriteError
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import (
    ChecksState,
    MergeMethod,
    MergeReadiness,
    MergeState,
)
from tests.support.gh import REF, merge_argv, merge_readiness_argv, result
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)

HEAD = "f" * 40

FIXTURE_READINESS = [
    ("merge-readiness-passing.json", MergeState.CLEAN, ChecksState.SUCCESS),
    ("merge-readiness-failing.json", MergeState.UNSTABLE, ChecksState.FAILURE),
    ("merge-readiness-pending.json", MergeState.UNSTABLE, ChecksState.PENDING),
    ("merge-readiness-no-checks.json", MergeState.CLEAN, None),
]


def host_for(call: ExpectedCall) -> GitHubHost:
    return GitHubHost(ReplayingCommandRunner([call]), PAGE_SIZE)


def read(stdout: str) -> MergeReadiness:
    call = ExpectedCall(merge_readiness_argv(), result(stdout))
    return host_for(call).read_merge_readiness(REF)


def with_values(merge_state: str | None = None, rollup: str | None = None) -> str:
    """The passing fixture with its merge state or rollup state changed."""
    payload = json.loads(load_fixture("merge-readiness-passing.json"))
    pull = payload["data"]["repository"]["pullRequest"]
    if merge_state is not None:
        pull["mergeStateStatus"] = merge_state
    if rollup is not None:
        pull["commits"]["nodes"][0]["commit"]["statusCheckRollup"]["state"] = rollup
    return json.dumps(payload)


@pytest.mark.parametrize(("name", "merge_state", "checks"), FIXTURE_READINESS)
def test_each_recorded_fixture_maps_to_its_readiness(
    name: str, merge_state: MergeState, checks: ChecksState | None
) -> None:
    stdout = load_fixture(name)
    pull = json.loads(stdout)["data"]["repository"]["pullRequest"]
    oid = pull["commits"]["nodes"][0]["commit"]["oid"]
    assert read(stdout) == MergeReadiness(oid, merge_state, checks)


def test_a_draft_merge_state_reads_without_error() -> None:
    assert read(with_values(merge_state="DRAFT")).merge_state is MergeState.DRAFT


def test_an_unknown_merge_state_names_the_value() -> None:
    with pytest.raises(HostError, match="unknown merge state 'SOON'"):
        read(with_values(merge_state="SOON"))


def test_an_unknown_rollup_state_names_the_value() -> None:
    with pytest.raises(HostError, match="unknown check state 'MAYBE'"):
        read(with_values(rollup="MAYBE"))


def test_a_pull_request_with_no_commit_is_a_host_error() -> None:
    payload = json.loads(load_fixture("merge-readiness-passing.json"))
    payload["data"]["repository"]["pullRequest"]["commits"]["nodes"] = []
    with pytest.raises(HostError, match="no commit"):
        read(json.dumps(payload))


def test_a_graphql_errors_array_names_the_read() -> None:
    with pytest.raises(HostError, match="merge readiness failed: nope"):
        read('{"errors": [{"message": "nope"}]}')


def test_a_non_zero_exit_names_the_read() -> None:
    call = ExpectedCall(merge_readiness_argv(), result("", 1, "gh: bad credentials"))
    with pytest.raises(HostError, match="reading merge readiness.*bad credentials"):
        host_for(call).read_merge_readiness(REF)


@pytest.mark.parametrize("method", list(MergeMethod))
def test_merge_runs_the_exact_argv_for_each_method(method: MergeMethod) -> None:
    runner = ReplayingCommandRunner(
        [ExpectedCall(merge_argv(method, HEAD), result(""))]
    )
    GitHubHost(runner, PAGE_SIZE).merge(REF, method, HEAD)
    runner.assert_all_called()
    assert "--delete-branch" not in runner.calls[0].argv
    assert "--auto" not in runner.calls[0].argv


def test_a_non_zero_merge_exit_is_a_write_error_with_the_stderr() -> None:
    stderr = "head branch was modified"
    call = ExpectedCall(merge_argv(MergeMethod.SQUASH, HEAD), result("", 1, stderr))
    with pytest.raises(HostWriteError, match=stderr):
        host_for(call).merge(REF, MergeMethod.SQUASH, HEAD)


def test_a_merge_timeout_is_raised_as_it_comes() -> None:
    error = CommandTimedOutError("gh timed out")
    call = ExpectedCall(merge_argv(MergeMethod.MERGE, HEAD), error=error)
    with pytest.raises(CommandTimedOutError):
        host_for(call).merge(REF, MergeMethod.MERGE, HEAD)
