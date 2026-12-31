"""GitHubHost's writes, through the replaying runner (design D6).

The author's type in `addComment.json` was added by hand: recording it again
would post a comment.
"""

import logging
from collections.abc import Callable
from dataclasses import dataclass

import pytest

from agent_pr_responder.errors import (
    CommandStartError,
    CommandTimedOutError,
    HostWriteError,
)
from agent_pr_responder.host import github_mutations
from agent_pr_responder.host.gh_runner import GH_TIMEOUT_SECONDS
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from tests.support.gh import (
    REF,
    gh_env,
    latest_review_request_call,
    mutation_argv,
    result,
    review_request_argv,
)
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)

THREAD = "PRRT_thread"
PULL = "PR_pull"
COMMENT = "IC_comment"
# Starts as `gh` reads a file for `-F`; with `-f` it is only text.
BODY = "@/etc/hosts"


@dataclass(frozen=True)
class Write:
    """One mutation: its call, how to make it and what a failure names."""

    argv: list[str]
    fixture: str
    call: Callable[[GitHubHost], object]
    named: str


WRITES = [
    Write(
        mutation_argv(
            github_mutations.REPLY_TO_THREAD_MUTATION,
            {"threadId": THREAD, "body": BODY},
        ),
        "addPullRequestReviewThreadReply.json",
        lambda host: host.reply_to_thread(REF, THREAD, BODY),
        f"the reply to thread {THREAD}",
    ),
    Write(
        mutation_argv(github_mutations.RESOLVE_THREAD_MUTATION, {"threadId": THREAD}),
        "resolveReviewThread.json",
        lambda host: host.resolve_thread(REF, THREAD),
        f"the resolve of thread {THREAD}",
    ),
    Write(
        mutation_argv(
            github_mutations.ADD_COMMENT_MUTATION,
            {"subjectId": PULL, "body": BODY},
        ),
        "addComment.json",
        lambda host: host.create_comment(REF, PULL, BODY),
        f"a new comment on pull request {PULL}",
    ),
    Write(
        mutation_argv(
            github_mutations.UPDATE_COMMENT_MUTATION, {"id": COMMENT, "body": BODY}
        ),
        "updateIssueComment.json",
        lambda host: host.update_comment(REF, COMMENT, BODY),
        f"the update of comment {COMMENT}",
    ),
]
WRITE_IDS = [write.fixture.removesuffix(".json") for write in WRITES]


def host_for(call: ExpectedCall) -> tuple[GitHubHost, ReplayingCommandRunner]:
    runner = ReplayingCommandRunner([call])
    return GitHubHost(runner, PAGE_SIZE), runner


@pytest.mark.parametrize("write", WRITES, ids=WRITE_IDS)
def test_write_accepts_the_recorded_response_and_logs_once(
    write: Write, caplog: pytest.LogCaptureFixture
) -> None:
    response = result(load_fixture(write.fixture))
    host, runner = host_for(ExpectedCall(write.argv, response))
    with caplog.at_level(logging.INFO):
        write.call(host)
    (call,) = runner.calls
    assert call.env == gh_env()
    assert call.timeout == GH_TIMEOUT_SECONDS
    assert "-F" not in call.argv
    (record,) = [r for r in caplog.records if r.levelno == logging.INFO]
    assert write.named in record.getMessage()


@pytest.mark.parametrize("write", WRITES, ids=WRITE_IDS)
def test_write_with_an_errors_array_fails(write: Write) -> None:
    stdout = '{"data": null, "errors": [{"message": "nope"}]}'
    host, _ = host_for(ExpectedCall(write.argv, result(stdout)))
    with pytest.raises(HostWriteError) as raised:
        write.call(host)
    assert str(raised.value) == f"writing {write.named} failed: nope"


@pytest.mark.parametrize("write", WRITES, ids=WRITE_IDS)
def test_write_with_a_non_zero_exit_fails(write: Write) -> None:
    failed = result("", 1, "gh: forbidden")
    host, _ = host_for(ExpectedCall(write.argv, failed))
    with pytest.raises(HostWriteError) as raised:
        write.call(host)
    message = str(raised.value)
    assert f"gh failed writing {write.named} (exit 1): gh: forbidden" == message


@pytest.mark.parametrize("write", WRITES, ids=WRITE_IDS)
def test_write_with_a_null_payload_fails(write: Write) -> None:
    name = write.fixture.removesuffix(".json")
    stdout = f'{{"data": {{"{name}": null}}}}'
    host, _ = host_for(ExpectedCall(write.argv, result(stdout)))
    with pytest.raises(HostWriteError, match="does not match"):
        write.call(host)


@pytest.mark.parametrize("write", WRITES, ids=WRITE_IDS)
@pytest.mark.parametrize(
    "error", [CommandStartError("no gh"), CommandTimedOutError("slow")]
)
def test_runner_error_passes_through(
    write: Write, error: CommandStartError | CommandTimedOutError
) -> None:
    host, _ = host_for(ExpectedCall(write.argv, error=error))
    with pytest.raises(type(error)) as raised:
        write.call(host)
    assert raised.value is error


def test_create_comment_returns_the_comment() -> None:
    write = WRITES[2]
    response = result(load_fixture(write.fixture))
    host, _ = host_for(ExpectedCall(write.argv, response))
    comment = host.create_comment(REF, PULL, BODY)
    assert comment.id.startswith("IC_")
    assert comment.url.startswith("https://github.com/")
    assert "#issuecomment-" in comment.url
    assert comment.author_login == "operator-login"


def review_request_host(
    edit: ExpectedCall, *after: ExpectedCall, before: str | None = "RRE_old"
) -> tuple[GitHubHost, ReplayingCommandRunner]:
    """A host replaying the event read, the edit, then `after`."""
    calls = [latest_review_request_call(before), edit, *after]
    runner = ReplayingCommandRunner(calls)
    return GitHubHost(runner, PAGE_SIZE), runner


@pytest.mark.parametrize("before", ["RRE_old", None])
def test_request_review_runs_gh_pr_edit_and_sees_the_new_event(
    before: str | None,
) -> None:
    edit = ExpectedCall(review_request_argv("@copilot"), result("url\n"))
    host, runner = review_request_host(
        edit, latest_review_request_call("RRE_new"), before=before
    )
    host.request_review(REF, "@copilot")
    made = runner.calls[1]
    assert made.env == gh_env()
    assert made.timeout == GH_TIMEOUT_SECONDS


@pytest.mark.parametrize("after", ["RRE_old", None])
def test_request_review_github_dropped_is_a_write_error(after: str | None) -> None:
    # Walkthrough step 7.3: `gh pr edit` exited 0 and GitHub recorded nothing.
    edit = ExpectedCall(review_request_argv("@copilot"), result("url\n"))
    before = None if after is None else "RRE_old"
    host, _ = review_request_host(
        edit, latest_review_request_call(after), before=before
    )
    with pytest.raises(HostWriteError, match="GitHub recorded no review request"):
        host.request_review(REF, "@copilot")


def test_request_review_failure_names_the_reviewer_and_pull_request() -> None:
    failed = result("", 1, "could not add reviewer")
    host, _ = review_request_host(ExpectedCall(review_request_argv("someone"), failed))
    with pytest.raises(HostWriteError) as raised:
        host.request_review(REF, "someone")
    message = str(raised.value)
    assert (
        "writing the review request to someone on github.com/cli/cli#15081" in message
    )
    assert "could not add reviewer" in message


def test_request_review_runner_error_passes_through() -> None:
    error = CommandTimedOutError("slow")
    host, _ = review_request_host(
        ExpectedCall(review_request_argv("someone"), error=error)
    )
    with pytest.raises(CommandTimedOutError):
        host.request_review(REF, "someone")
