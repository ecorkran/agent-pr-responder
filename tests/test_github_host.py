import json
from collections.abc import Callable
from dataclasses import replace
from datetime import UTC, datetime

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host import github_queries
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import (
    Operator,
    PullRequest,
    PullRequestState,
    RepositoryPermission,
    SubmittedReview,
)
from tests.support.gh import (
    REF,
    branch_head_argv,
    comments_argv,
    pull_request_argv,
    result,
    reviews_argv,
    threads_argv,
    viewer_argv,
)
from tests.support.pages import pull_request_page, thread_node, threads_page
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
    assert pull_request.id.startswith("PR_")
    assert pull_request.base_ref == "babakks/event-listen-deleted-sub"
    assert pull_request.is_draft is False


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
            "author": {"__typename": "User", "login": "someone"},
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


def test_draft_pull_request_maps() -> None:
    assert pull_request_with(isDraft=True).is_draft is True


def review(number: int, login: str | None, submitted_at: str | None) -> object:
    author = None if login is None else {"__typename": "User", "login": login}
    return {
        "id": f"PRR_{number}",
        "author": author,
        "submittedAt": submitted_at,
        "comments": {"nodes": []},
    }


def reviews_page(nodes: list[object], has_next: bool, cursor: str | None) -> str:
    connection = {
        "pageInfo": {"hasNextPage": has_next, "endCursor": cursor},
        "nodes": nodes,
    }
    pull_request = {"reviews": connection}
    return json.dumps({"data": {"repository": {"pullRequest": pull_request}}})


def test_read_reviews_from_the_recording() -> None:
    host = host_for(
        ExpectedCall(reviews_argv(PAGE_SIZE), result(load_fixture("reviews.json")))
    )
    reviews = host.read_reviews(REF)
    assert [r.author_login for r in reviews] == [
        "copilot-pull-request-reviewer",
        *["babakks"] * 4,
        "BagToad",
    ]
    assert [r.author_is_bot for r in reviews] == [True, *[False] * 5]
    assert replace(reviews[0], first_comment_body=None) == SubmittedReview(
        "PRR_kwDODKw3uc8AAAABYkADsA",
        "copilot-pull-request-reviewer",
        datetime(2026, 11, 17, 17, 25, 19, tzinfo=UTC),
        author_is_bot=True,
    )


def test_an_app_and_a_person_are_told_apart_in_every_read() -> None:
    """From recordings, and a comment written by hand: the recorded one has none."""
    reviews, threads = "squadron-reviews.json", "squadron-threads.json"
    nodes: list[dict[str, object]] = [
        {
            "id": f"IC_{kind}",
            "author": {"__typename": kind, "login": "same-login"},
            "body": "hello",
            "createdAt": "2026-11-22T12:00:00Z",
            "url": "https://github.com/cli/cli/pull/15081#issuecomment-1",
        }
        for kind in ("Bot", "User")
    ]
    comments = pull_request_page("comments", nodes)
    pull = json.loads(load_fixture("pull-request.json"))
    pull["data"]["repository"]["pullRequest"]["author"]["__typename"] = "Bot"
    calls = [
        ExpectedCall(reviews_argv(PAGE_SIZE), result(load_fixture(reviews))),
        ExpectedCall(threads_argv(PAGE_SIZE), result(load_fixture(threads))),
        ExpectedCall(comments_argv(PAGE_SIZE), result(comments)),
        ExpectedCall(pull_request_argv(), result(json.dumps(pull))),
    ]
    host = GitHubHost(ReplayingCommandRunner(calls), PAGE_SIZE)

    authors = {(r.author_login, r.author_is_bot) for r in host.read_reviews(REF)}
    in_threads = {
        (comment.author_login, comment.author_is_bot)
        for thread in host.read_review_threads(REF)
        for comment in thread.comments
    }

    assert authors == in_threads == {("github-actions", True), ("example-owner", False)}
    assert [c.author_is_bot for c in host.read_comments(REF)] == [True, False]
    assert host.read_pull_request(REF).author_is_bot


def test_read_reviews_gives_the_first_comment_of_each() -> None:
    host = host_for(
        ExpectedCall(
            reviews_argv(PAGE_SIZE), result(load_fixture("squadron-reviews.json"))
        )
    )

    bodies = [review.first_comment_body for review in host.read_reviews(REF)]

    workflow, squadron, reply, empty = bodies
    assert workflow is not None and squadron is not None
    assert squadron.startswith("<!-- squadron-finding:")
    assert reply == "Fixture reply."
    assert empty is None


def test_reviews_without_the_comments_key_fail() -> None:
    recorded = json.loads(load_fixture("squadron-reviews.json"))
    for node in recorded["data"]["repository"]["pullRequest"]["reviews"]["nodes"]:
        del node["comments"]
    call = ExpectedCall(reviews_argv(PAGE_SIZE), result(json.dumps(recorded)))

    with pytest.raises(HostError, match="comments"):
        host_for(call).read_reviews(REF)


def test_two_pages_of_reviews_join_without_pending_ones() -> None:
    first = [review(1, None, "2026-11-22T12:00:00Z"), review(2, "a", None)]
    second = [review(3, "b", "2026-11-22T13:00:00Z")]
    host = GitHubHost(
        ReplayingCommandRunner(
            [
                ExpectedCall(
                    reviews_argv(PAGE_SIZE),
                    result(reviews_page(first, True, "next")),
                ),
                ExpectedCall(
                    reviews_argv(PAGE_SIZE, "next"),
                    result(reviews_page(second, False, None)),
                ),
            ]
        ),
        PAGE_SIZE,
    )
    reviews = host.read_reviews(REF)
    assert [(r.id, r.author_login) for r in reviews] == [
        ("PRR_1", None),
        ("PRR_3", "b"),
    ]


def branch_head(branch: str, ref_node: object) -> str | None:
    stdout = json.dumps({"data": {"repository": {"ref": ref_node}}})
    host = host_for(ExpectedCall(branch_head_argv(branch), result(stdout)))
    return host.read_branch_head(REF, branch)


def test_read_branch_head() -> None:
    assert branch_head("topic", {"target": {"oid": "a" * 40}}) == "a" * 40


def test_missing_branch_has_no_head() -> None:
    assert branch_head("gone", None) is None


def test_branch_name_is_a_variable_never_query_text() -> None:
    branch = 'odd") { id } #'
    # The replaying runner fails unless the argv holds the unchanged query.
    assert branch_head(branch, None) is None
    assert branch not in github_queries.BRANCH_HEAD_QUERY


def test_branch_head_without_a_repository_fails() -> None:
    stdout = '{"data": {"repository": null}}'
    host = host_for(ExpectedCall(branch_head_argv("topic"), result(stdout)))
    with pytest.raises(HostError, match="branch head: no repository cli/cli"):
        host.read_branch_head(REF, "topic")


NEW_READS: list[tuple[list[str], Callable[[GitHubHost], object], str]] = [
    (reviews_argv(PAGE_SIZE), lambda host: host.read_reviews(REF), "reviews"),
    (
        branch_head_argv("topic"),
        lambda host: host.read_branch_head(REF, "topic"),
        "branch head",
    ),
]


@pytest.mark.parametrize(("argv", "read", "name"), NEW_READS)
def test_new_read_with_an_errors_array_fails(
    argv: list[str], read: Callable[[GitHubHost], object], name: str
) -> None:
    stdout = '{"errors": [{"message": "nope"}]}'
    host = host_for(ExpectedCall(argv, result(stdout)))
    with pytest.raises(HostError, match=f"{name} failed: nope"):
        read(host)


@pytest.mark.parametrize(("argv", "read", "name"), NEW_READS)
def test_new_read_with_a_non_zero_exit_fails(
    argv: list[str], read: Callable[[GitHubHost], object], name: str
) -> None:
    host = host_for(ExpectedCall(argv, result("", 1, "gh: bad credentials")))
    with pytest.raises(HostError, match=f"reading {name}.*bad credentials"):
        read(host)
