import json

import pytest

from review_agent.errors import HostError
from review_agent.host.github import PAGE_SIZE, GitHubHost
from review_agent.host.port import (
    Operator,
    PullRequest,
    PullRequestState,
    RepositoryPermission,
)
from tests.support.gh import (
    REF,
    comments_argv,
    pull_request_argv,
    result,
    threads_argv,
    viewer_argv,
)
from tests.support.pages import thread_node, threads_page
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)


def host_for(call: ExpectedCall) -> GitHubHost:
    return GitHubHost(ReplayingCommandRunner([call]), PAGE_SIZE)


def test_identify_operator() -> None:
    host = host_for(ExpectedCall(viewer_argv(), result(load_fixture("viewer.json"))))
    assert host.identify_operator("github.com") == Operator(
        "github.com", "operator-login"
    )


def test_read_pull_request() -> None:
    host = host_for(
        ExpectedCall(pull_request_argv(), result(load_fixture("pull-request.json")))
    )
    pull_request = host.read_pull_request(REF)
    assert pull_request.ref == REF
    assert pull_request.state is PullRequestState.MERGED
    assert pull_request.author_login == "babakks"
    assert pull_request.url == "https://github.com/cli/cli/pull/15081"
    assert pull_request.head_ref == "babakks/event-check-suite"
    assert len(pull_request.head_sha) == 40


def test_read_review_threads() -> None:
    host = host_for(
        ExpectedCall(threads_argv(PAGE_SIZE), result(load_fixture("threads.json")))
    )
    threads = host.read_review_threads(REF)
    assert len(threads) == 6
    unresolved = [t for t in threads if not t.is_resolved]
    assert [t.path for t in unresolved] == [
        "pkg/cmd/event/shared/hint.go",
        "pkg/cmd/run/view/hint.go",
    ]
    assert unresolved[0].line == 35
    assert not any(t.comments_truncated for t in threads)
    for thread in threads:
        assert thread.comments[0].author_login == "copilot-pull-request-reviewer"
        for comment in thread.comments:
            assert comment.created_at.tzinfo is not None


def test_read_comments_recorded_empty() -> None:
    host = host_for(
        ExpectedCall(comments_argv(PAGE_SIZE), result(load_fixture("comments.json")))
    )
    assert host.read_comments(REF) == []


# Hand-written responses below: the recorded pull request has none of these cases.


def test_pull_request_with_no_author() -> None:
    data = json.loads(load_fixture("pull-request.json"))
    data["data"]["repository"]["pullRequest"]["author"] = None
    host = host_for(ExpectedCall(pull_request_argv(), result(json.dumps(data))))
    assert host.read_pull_request(REF).author_login is None


def test_thread_with_truncated_comments_and_deleted_author() -> None:
    node = thread_node(1)
    node["comments"] = {
        "pageInfo": {"hasNextPage": True},
        "nodes": [
            {
                "author": None,
                "body": "gone",
                "createdAt": "2026-11-22T12:00:00Z",
                "url": "https://github.com/cli/cli/pull/15081#discussion_r1",
            }
        ],
    }
    host = host_for(
        ExpectedCall(threads_argv(PAGE_SIZE), result(threads_page([node], False, None)))
    )
    (thread,) = host.read_review_threads(REF)
    assert thread.comments_truncated
    assert thread.comments[0].author_login is None


def test_comments_page_with_comments() -> None:
    nodes = [
        {
            "id": "IC_1",
            "author": {"login": "someone"},
            "body": "hello",
            "createdAt": "2026-11-22T12:00:00+02:00",
            "url": "https://github.com/cli/cli/pull/15081#issuecomment-1",
        },
        {
            "id": "IC_2",
            "author": None,
            "body": "bye",
            "createdAt": "2026-11-22T13:00:00Z",
            "url": "https://github.com/cli/cli/pull/15081#issuecomment-2",
        },
    ]
    connection = {"pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": nodes}
    stdout = json.dumps(
        {"data": {"repository": {"pullRequest": {"comments": connection}}}}
    )
    host = host_for(ExpectedCall(comments_argv(PAGE_SIZE), result(stdout)))
    comments = host.read_comments(REF)
    assert [c.id for c in comments] == ["IC_1", "IC_2"]
    assert comments[1].author_login is None
    assert all(c.created_at.tzinfo is not None for c in comments)


def test_pull_request_null_without_errors() -> None:
    stdout = '{"data": {"repository": {"pullRequest": null}}}'
    host = host_for(ExpectedCall(pull_request_argv(), result(stdout)))
    with pytest.raises(HostError, match="pull request: no pull request cli/cli#15081"):
        host.read_pull_request(REF)


def test_read_pull_request_fork_and_permission_from_recording() -> None:
    host = host_for(
        ExpectedCall(pull_request_argv(), result(load_fixture("pull-request.json")))
    )
    pull_request = host.read_pull_request(REF)
    assert pull_request.is_cross_repository is False
    assert pull_request.viewer_permission == RepositoryPermission.READ


def pull_request_with(**fields: object) -> PullRequest:
    data = json.loads(load_fixture("pull-request.json"))
    data["data"]["repository"]["pullRequest"].update(fields)
    host = host_for(ExpectedCall(pull_request_argv(), result(json.dumps(data))))
    return host.read_pull_request(REF)


def test_null_head_repository_gives_no_permission() -> None:
    assert pull_request_with(headRepository=None).viewer_permission is None


def test_null_viewer_permission_gives_no_permission() -> None:
    pull_request = pull_request_with(headRepository={"viewerPermission": None})
    assert pull_request.viewer_permission is None


@pytest.mark.parametrize("permission", list(RepositoryPermission))
def test_each_permission_maps(permission: RepositoryPermission) -> None:
    pull_request = pull_request_with(
        headRepository={"viewerPermission": permission.value}
    )
    assert pull_request.viewer_permission is permission


def test_cross_repository_true_maps() -> None:
    assert pull_request_with(isCrossRepository=True).is_cross_repository is True
