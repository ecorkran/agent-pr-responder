"""Which paths of the state directory two pull requests share."""

from __future__ import annotations

from pathlib import Path

import pytest

from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.workspace.workspace_paths import WorkspacePaths, jobs_dir

STATE = Path("/state")
FIRST = PullRequestRef("github.com", "owner", "name", 1)


@pytest.mark.parametrize(
    "other",
    [
        PullRequestRef("github.com", "owner", "name", 2),
        PullRequestRef("github.com", "owner", "other", 1),
        PullRequestRef("github.com", "other", "name", 1),
        PullRequestRef("example.ghe.com", "owner", "name", 1),
    ],
)
def test_two_pull_requests_share_no_job_path_and_no_worktree(
    other: PullRequestRef,
) -> None:
    first, second = WorkspacePaths(STATE, FIRST), WorkspacePaths(STATE, other)

    for paths in (first, second):
        job = paths.job
        assert job.directory.is_relative_to(jobs_dir(STATE))
        for path in (job.index, job.gh_config_dir, job.git_config):
            assert path.parent == job.directory
    assert not first.job.directory.is_relative_to(second.job.directory)
    assert not second.job.directory.is_relative_to(first.job.directory)
    assert first.worktree != second.worktree
