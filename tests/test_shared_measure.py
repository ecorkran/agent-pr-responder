"""The measure over every author (slice 110 design, D11)."""

from __future__ import annotations

from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.port import PullRequestState
from agent_pr_responder.measure import Measure
from agent_pr_responder.measure_report import render_measure_report
from agent_pr_responder.round_record import OutcomeResult, RoundState
from agent_pr_responder.shared_measure import collect_shared_measure
from tests.support.end_rounds import finished_round
from tests.support.gh import authored_pull_requests_argv, result
from tests.support.host_setup import add_review, seed_record
from tests.support.list_answers import list_step
from tests.support.pages import authored_pull_requests_page
from tests.support.recording_host import HostCall, HostMethod
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner
from tests.support.round_helpers import NOW, open_thread
from tests.support.run_stage import recorded_round
from tests.support.shared_text import SHARED_REPOSITORY
from tests.support.shared_watch import (
    LIST_TEXT,
    MERGE_TEXT,
    SharedStage,
    shared_stage,
)

SINCE = date(2026, 9, 1)


def measure_of(stage: SharedStage) -> Measure:
    app, service = stage.load_config().shared_instance()
    return collect_shared_measure(app, service, lambda ref: stage.hosts, NOW)


def test_the_apps_records_are_counted_on_everybodys_pull_requests(
    tmp_path: Path,
) -> None:
    stage = shared_stage(tmp_path, MERGE_TEXT)
    first, second, third = (
        stage.open(1, "alice"),
        stage.open(2, "bob"),
        stage.open(3, "alice"),
    )
    seed_record(first, finished_round(1, result=OutcomeResult.READY))
    handed = recorded_round(1, RoundState.HANDED_TO_PERSON)
    seed_record(second, handed.model_copy(update={"reason": "a check failed"}))
    # Written by a person with the app's name: not a record.
    third.writes_as_app = False
    seed_record(third, finished_round(1, result=OutcomeResult.READY))

    measure = measure_of(stage)

    assert (measure.reviewed, measure.ready, measure.handed_to_person) == (2, 1, 1)
    assert measure.handed == ((second.pull_request.url, "a check failed"),)
    assert (measure.listed, measure.opened_since) == (0, SINCE)
    assert measure.sections_without_merge == ()
    asked = HostCall(
        HostMethod.LIST_PULL_REQUESTS, ("github.com", "owner", "name", None, SINCE)
    )
    assert asked in stage.hosts.calls


def test_a_listed_pull_request_has_a_line_of_its_own(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path, LIST_TEXT)
    host = stage.open()
    add_review(host)
    host.threads.append(open_thread("T1"))
    stage.worker.steps.append(list_step(T1="real"))
    stage.watcher().poll()

    measure = measure_of(stage)

    assert (measure.reviewed, measure.listed, measure.share) == (0, 1, None)
    text = render_measure_report(measure, stage.config_path)
    assert "Covers        pull requests by anyone, opened since 2026-09-01\n" in text
    assert "Listed        1  (left to people, not in the share)\n" in text
    assert f"to merge passing pull requests of {SHARED_REPOSITORY}, set" in text
    assert str(stage.config_path) not in text


def test_a_comment_that_cannot_be_read_does_not_stop_the_report(
    tmp_path: Path,
) -> None:
    stage = shared_stage(tmp_path, LIST_TEXT)
    broken, counted = stage.open(1), stage.open(2)
    broken.create_comment(
        broken.pull_request.ref, "PR", "<!-- agent-pr-responder:list -->"
    )
    seed_record(counted, finished_round(1, result=OutcomeResult.READY))
    merged = replace(counted.pull_request, state=PullRequestState.MERGED)
    counted.pull_request = merged
    measure = measure_of(stage)
    assert [url for url, _ in measure.unreadable] == [broken.pull_request.url]
    assert measure.ready == 1


@pytest.mark.parametrize("text", [None, "reviewers = ["], ids=["missing", "invalid"])
def test_a_team_without_settings_gets_no_hint(tmp_path: Path, text: str | None) -> None:
    stage = shared_stage(tmp_path, text)
    assert measure_of(stage).sections_without_merge == ()


def search_argv(query: str) -> list[str]:
    argv = authored_pull_requests_argv(PAGE_SIZE, author="x")
    return [
        f"searchQuery={query}" if part.startswith("searchQuery=") else part
        for part in argv
    ]


def test_the_search_leaves_out_the_author_and_takes_a_first_day() -> None:
    argv = search_argv("repo:example-owner/example-repo-1 is:pr created:>=2026-09-01")
    url = "https://github.com/example-owner/example-repo-1/pull/1"
    page = authored_pull_requests_page({url: "OPEN"}, issue_count=1)
    gh = ReplayingCommandRunner([ExpectedCall(argv, result(page))])
    (listed,) = GitHubHost(gh, PAGE_SIZE).list_pull_requests(
        "github.com", "example-owner", "example-repo-1", None, SINCE
    )
    assert listed.url == url


def test_more_than_the_search_returns_fails_the_report() -> None:
    argv = search_argv("repo:example-owner/example-repo-1 is:pr created:>=2026-09-01")
    url = "https://github.com/example-owner/example-repo-1/pull/1"
    page = authored_pull_requests_page({url: "OPEN"}, issue_count=2000)
    gh = ReplayingCommandRunner([ExpectedCall(argv, result(page))])
    with pytest.raises(HostError, match="matched 2000 pull requests"):
        GitHubHost(gh, PAGE_SIZE).list_pull_requests(
            "github.com", "example-owner", "example-repo-1", None, SINCE
        )
