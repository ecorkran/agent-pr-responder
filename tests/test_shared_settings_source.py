"""A repository's listing and the settings of its pull requests (slice 110, D3, D6)."""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.config import load_config
from agent_pr_responder.errors import (
    HostError,
    RepositoryNotConfiguredError,
    RoundRefusedError,
    SettingsError,
)
from agent_pr_responder.host import github_queries
from agent_pr_responder.host.gh_calls import MAX_PAGES, build_argv
from agent_pr_responder.host.github import GitHubHost
from agent_pr_responder.host.port import OpenPullRequest, Operator
from agent_pr_responder.participants import Participants
from agent_pr_responder.review_state import read_round_context
from agent_pr_responder.team_settings import (
    SETTINGS_PATH,
    SharedSettingsSource,
    parse_team_file,
)
from tests.support.app_api import SLUG
from tests.support.gh import result
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.replaying_runner import (
    ExpectedCall,
    ReplayingCommandRunner,
    load_fixture,
)
from tests.support.run_stage import RUN_URL
from tests.support.shared_text import shared_text
from tests.support.workspace_setup import REF, pull_request

OWNER, NAME = "example-owner", "example-repo-1"
FIX_TEXT = (
    'reviewers = ["reviewer"]\nround_limit = 2\nchecks = [["true"]]\n'
    '[defaults]\nrespond = "fix"\n'
)


def argv(query: str, cursor: str | None = None, **typed: int) -> list[str]:
    fields = {"owner": OWNER, "name": NAME, "settings": f"HEAD:{SETTINGS_PATH}"}
    if cursor is not None:
        fields["cursor"] = cursor
    return build_argv("github.com", query, fields, typed)


def listing_call(stdout: str, cursor: str | None = None) -> ExpectedCall:
    query = github_queries.REPOSITORY_PULL_REQUESTS_QUERY
    return ExpectedCall(argv(query, cursor, pageSize=2), result(stdout))


def host_with(*calls: ExpectedCall) -> GitHubHost:
    return GitHubHost(ReplayingCommandRunner(list(calls)), 2)


@pytest.mark.parametrize("recorded", ["missing", "present"])
def test_a_listing_with_the_settings_file(recorded: str) -> None:
    stdout = load_fixture(f"repository-pull-requests-{recorded}.json")
    host = host_with(listing_call(stdout))

    read = host.read_repository_pull_requests("github.com", OWNER, NAME, SETTINGS_PATH)

    first, second = read.pull_requests
    assert first == OpenPullRequest(
        f"https://github.com/{OWNER}/{NAME}/pull/13",
        OWNER,
        False,
        False,
        False,
        "2eed17b324a17aa135023ddb0d0869226adaf642",
    )
    assert second.url.endswith("/pull/14")
    if recorded == "missing":
        assert read.settings_text is None
    else:
        assert read.settings_text is not None
        assert parse_team_file(read.settings_text).reviewers == ["github-actions"]


@pytest.mark.parametrize("recorded", ["missing", "present"])
def test_the_settings_file_alone(recorded: str) -> None:
    stdout = load_fixture(f"settings-file-{recorded}.json")
    call = ExpectedCall(argv(github_queries.SETTINGS_FILE_QUERY), result(stdout))
    text = host_with(call).read_settings_file("github.com", OWNER, NAME, SETTINGS_PATH)
    assert (text is None) is (recorded == "missing")


def page(settings: object, number: int, has_next: bool, **fields: object) -> str:
    """One hand-written page with one pull request, by a bot unless given."""
    node = {
        "url": f"https://github.com/{OWNER}/{NAME}/pull/{number}",
        "author": {"__typename": "Bot", "login": "updates"},
        "isDraft": True,
        "isCrossRepository": True,
        "headRefOid": "head",
        **fields,
    }
    pages = {"hasNextPage": has_next, "endCursor": f"after-{number}"}
    repository = {
        "object": settings,
        "pullRequests": {"pageInfo": pages, "nodes": [node]},
    }
    return json.dumps({"data": {"repository": repository}})


def test_more_than_one_page_goes_by_the_first_ones_file() -> None:
    old, new = ({"text": text, "isTruncated": False} for text in ("old", "new"))
    host = host_with(
        listing_call(page(old, 1, True)),
        listing_call(page(new, 2, False, author=None), "after-1"),
    )
    read = host.read_repository_pull_requests("github.com", OWNER, NAME, SETTINGS_PATH)
    assert read.settings_text == "old"
    one, two = read.pull_requests
    assert (one.author_login, one.author_is_bot) == ("updates", True)
    assert one.is_draft and one.is_cross_repository
    assert (two.author_login, two.author_is_bot) == (None, False)


FURTHER_PAGES = [
    listing_call(
        page(None, number, True), None if number == 1 else f"after-{number - 1}"
    )
    for number in range(1, MAX_PAGES + 1)
]


@pytest.mark.parametrize(
    ("calls", "message"),
    [
        (FURTHER_PAGES, f"more than {MAX_PAGES} pages"),
        ([listing_call(page({}, 1, False))], "is no text file"),
        (
            [listing_call(page({"text": "cut", "isTruncated": True}, 1, False))],
            "is no text file, or too long",
        ),
        ([listing_call('{"data": {"repository": null}}')], "no repository"),
        ([listing_call(page(None, 1, False, url="x"))], "not a pull-request URL"),
    ],
    ids=["bound", "directory", "long", "repository", "url"],
)
def test_a_listing_that_cannot_be_used(calls: list[ExpectedCall], message: str) -> None:
    with pytest.raises(HostError, match=message):
        host_with(*calls).read_repository_pull_requests(
            "github.com", OWNER, NAME, SETTINGS_PATH
        )


def source_for(tmp_path: Path, text: str | None = None) -> SharedSettingsSource:
    path = tmp_path / "config.toml"
    path.write_text(text or shared_text(), encoding="utf-8")
    return SharedSettingsSource(path, lambda: load_config(path).shared_instance())


def host_of(settings_text: str | None, author: str = "alice") -> RecordingHost:
    request = replace(pull_request("head"), author_login=author)
    host = RecordingHost(Operator(REF.host, f"{SLUG}[bot]"), request)
    host.settings_text = settings_text
    return host


def test_a_repository_that_is_not_listed_is_refused_before_any_call(
    tmp_path: Path,
) -> None:
    source = source_for(tmp_path, shared_text({"github.com/owner/other": 1}))
    host = host_of(FIX_TEXT)
    with pytest.raises(RepositoryNotConfiguredError, match="github.com/owner/name"):
        read_round_context(RUN_URL, source, host)
    assert host.calls == []


def test_the_app_writes_and_the_author_owns(tmp_path: Path) -> None:
    host = host_of(FIX_TEXT)
    context = read_round_context(RUN_URL, source_for(tmp_path), host)
    assert context.participants == Participants(
        REF.host, SLUG, "alice", writer_is_app=True
    )
    assert context.repository.reviewers == ["reviewer"]
    # No call asks who is signed in.
    assert host.methods() == [
        HostMethod.READ_PULL_REQUEST,
        HostMethod.READ_SETTINGS_FILE,
        HostMethod.READ_COMMENTS,
    ]


def test_the_file_is_read_once_for_one_question_and_again_for_the_next(
    tmp_path: Path,
) -> None:
    source, host = source_for(tmp_path), host_of(FIX_TEXT)
    settings = source.for_repository(REF)
    writer = settings.read_writer(host)
    for _ in range(2):
        settings.for_pull_request(writer, host.pull_request, host)
    assert host.methods() == [HostMethod.READ_SETTINGS_FILE]

    host.settings_text = FIX_TEXT.replace('"fix"', '"list"')
    with pytest.raises(RoundRefusedError, match="its findings are listed, not fixed"):
        read_round_context(RUN_URL, source, host)


def test_a_poll_gives_the_file_it_has(tmp_path: Path) -> None:
    source, host = source_for(tmp_path), host_of(None)
    settings = source.for_repository(REF)
    settings.use_team_file(FIX_TEXT)
    settings.for_pull_request(settings.read_writer(host), host.pull_request, host)
    assert host.calls == []


@pytest.mark.parametrize(
    ("text", "error", "message"),
    [
        (None, SettingsError, f"owner/name has no {SETTINGS_PATH} on its default"),
        ("reviewers = 1\n", SettingsError, "reviewers"),
        ("own_review = true\n" + FIX_TEXT, SettingsError, "no own review to run"),
        (
            FIX_TEXT.replace('"fix"', '"off"'),
            RoundRefusedError,
            'nothing is done with it: respond is "off"',
        ),
    ],
    ids=["missing", "invalid", "own review", "off"],
)
def test_no_round_without_usable_settings(
    tmp_path: Path, text: str | None, error: type[Exception], message: str
) -> None:
    host = host_of(text)
    with pytest.raises(error, match=message):
        read_round_context(RUN_URL, source_for(tmp_path), host)
    assert HostMethod.READ_COMMENTS not in host.methods()
