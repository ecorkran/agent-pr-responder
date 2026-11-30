"""The test infrastructure for a whole round builds and behaves as it says."""

from pathlib import Path

import pytest

from review_agent.errors import HostWriteError, PushFailedError
from review_agent.host.port import HostPort, ReviewThread, ThreadComment
from review_agent.workspace import CommitIdentity
from tests.support.findings import CREATED_AT
from tests.support.recording_host import HostMethod
from tests.support.round_helpers import (
    NOW,
    PushThenTimeout,
    branch_head,
    fixed_clock,
    host_for,
    round_workspace,
)
from tests.support.workspace_setup import PULL_BRANCH, REF, locked_worktree

THREAD = ReviewThread(
    "T1",
    False,
    False,
    "file.txt",
    1,
    (ThreadComment("reviewer", "wrong", CREATED_AT, "https://host/c/1"),),
    False,
)


def test_recording_host_records_and_applies_writes(tmp_path: Path) -> None:
    local = round_workspace(tmp_path)
    host: HostPort
    recording = host = host_for(local)
    recording.threads.append(THREAD)
    created = host.create_comment(REF, "PR", "first")
    host.update_comment(REF, created.id, "second")
    host.reply_to_thread(REF, "T1", "done")
    host.resolve_thread(REF, "T1")
    host.request_review(REF, "someone")
    assert [comment.body for comment in host.read_comments(REF)] == ["second"]
    (thread,) = host.read_review_threads(REF)
    assert thread.is_resolved
    assert [comment.body for comment in thread.comments] == ["wrong", "done"]
    assert recording.review_requests == ["someone"]
    assert recording.methods()[-2:] == [
        HostMethod.READ_COMMENTS,
        HostMethod.READ_REVIEW_THREADS,
    ]
    assert len(recording.writes()) == 5
    assert host.read_branch_head(REF, PULL_BRANCH) == local.head
    assert host.read_branch_head(REF, "gone") is None


@pytest.mark.parametrize("after", [False, True])
def test_scripted_failure_on_the_nth_call(tmp_path: Path, after: bool) -> None:
    host = host_for(round_workspace(tmp_path))
    error = HostWriteError("scripted")
    host.fail(HostMethod.CREATE_COMMENT, error, on_call=2, after=after)
    host.create_comment(REF, "PR", "one")
    with pytest.raises(HostWriteError, match="scripted"):
        host.create_comment(REF, "PR", "two")
    assert len(host.comments) == (2 if after else 1)


def test_push_that_times_out_after_the_remote_accepted_it(tmp_path: Path) -> None:
    local = round_workspace(tmp_path, PushThenTimeout())
    identity = CommitIdentity("n", "e@x.invalid")
    with locked_worktree(local.workspace, host_for(local).pull_request) as worktree:
        commit = worktree.commit_change(worktree.tree_id(), "Change", identity)
        with pytest.raises(PushFailedError, match="took too long"):
            worktree.push(commit, PULL_BRANCH)
    assert branch_head(local) == commit
    assert fixed_clock() == NOW
