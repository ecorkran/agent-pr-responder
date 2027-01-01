"""The shared pass: what it goes through, and what it prints (slice 110, D11)."""

from __future__ import annotations

from dataclasses import replace
from datetime import timedelta
from pathlib import Path

import pytest

from agent_pr_responder.errors import ConfigError, HostError
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.host.port import ChecksState, MergeReadiness, MergeState
from agent_pr_responder.team_settings import SETTINGS_PATH
from agent_pr_responder.utc_time import format_utc
from agent_pr_responder.watch import PollResult, watch
from tests.support.end_rounds import finished_round
from tests.support.host_setup import add_review, answer_threads, seed_record
from tests.support.recording_host import HostCall, HostMethod, RecordingHost
from tests.support.round_helpers import NOW
from tests.support.shared_text import SHARED_REPOSITORY
from tests.support.shared_watch import (
    FIX_TEXT,
    MERGE_TEXT,
    REVIEWERS,
    SharedStage,
    shared_stage,
)
from tests.support.watch_stage import EXAMINATION, POLL_SECONDS

OTHER = "github.com/owner/other"
PASSED = PollResult(failed=False, poll_seconds=POLL_SECONDS)
FAILED = replace(PASSED, failed=True)


def due(stage: SharedStage, number: int = 1) -> RecordingHost:
    """A pull request with a review that the worker's script answers."""
    host = stage.open(number)
    add_review(host)
    answer_threads(host, stage.worker, {f"T{number}": "rejected"})
    return host


def repository_line(stage: SharedStage, text: str, key: str = SHARED_REPOSITORY) -> str:
    return f"{format_utc(stage.clock.time)}  {key}  {text}"


def test_the_loop_drives_a_shared_watcher(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path)
    stage.configure({"github.com/Owner/Name": 5, OTHER: 5})
    host = stage.open()

    def no_sleep(seconds: float) -> None:
        pytest.fail("one poll does not sleep")

    assert watch(stage.watcher(), no_sleep, once=True) == PASSED

    assert stage.lines == [
        f"watching github.com as example-app: {SHARED_REPOSITORY}, {OTHER}",
        stage.line(host, "no round (for alice): no review is due"),
        repository_line(
            stage, f"{OTHER} has no {SETTINGS_PATH} on its default branch", OTHER
        ),
    ]


def test_a_start_with_a_wrong_file_is_refused_before_the_host(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path)
    stage.config_path.write_text("not toml [", encoding="utf-8")
    with pytest.raises(ConfigError):
        stage.watcher().start()
    assert stage.hosts.calls == [] and stage.lines == []


def test_one_listing_and_three_reads_find_that_nothing_is_due(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path)
    host = stage.open()
    stage.watcher().poll()
    assert stage.hosts.calls == [
        HostCall(
            HostMethod.READ_REPOSITORY_PULL_REQUESTS,
            ("github.com", "owner", "name", SETTINGS_PATH),
        )
    ]
    assert host.methods() == EXAMINATION
    # The listing is read with the token that cannot push.
    assert stage.reached[0] == (SHARED_REPOSITORY, TokenPurpose.LIST)


def test_a_round_and_then_the_end_have_a_line_each(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path, MERGE_TEXT)
    host = due(stage)
    head = host.pull_request.head_sha
    host.readiness = MergeReadiness(head, MergeState.CLEAN, ChecksState.SUCCESS)
    watcher = stage.watcher()

    assert watcher.poll() == PASSED

    run, report = stage.lines
    due_text = "review PRR_1 by reviewer, submitted 2026-11-30T00:00:00Z"
    assert run == stage.line(host, f"run (fix, for alice): {due_text}")
    assert report.startswith("Pull request")

    assert watcher.poll() == PASSED
    assert stage.lines[2:] == [stage.line(host, f"end (for alice): merged at {head}")]


def test_a_clean_review_after_a_push_ends_without_anybody_asking(
    tmp_path: Path,
) -> None:
    """The review counts once a round has recorded it, which the pass does."""
    stage = shared_stage(tmp_path, MERGE_TEXT)
    host = stage.open()
    head = host.pull_request.head_sha
    seed_record(host, finished_round(1, head_after=head))
    host.readiness = MergeReadiness(head, MergeState.CLEAN, ChecksState.SUCCESS)
    watcher = stage.watcher()

    assert watcher.poll() == PASSED
    assert "no round" in stage.lines[-1]
    assert HostMethod.MERGE not in host.methods()

    add_review(host, "PRR_2")
    later = NOW + timedelta(hours=1)
    host.reviews[-1] = replace(host.reviews[-1], submitted_at=later)
    assert watcher.poll() == PASSED
    assert watcher.poll() == PASSED

    assert stage.lines[-1] == stage.line(host, f"end (for alice): merged at {head}")
    assert stage.worker.prompts == []


def test_a_dry_run_says_what_it_would_do(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path, MERGE_TEXT)
    round_, ended = due(stage), stage.open(2, "bob")
    head = ended.pull_request.head_sha
    seed_record(ended, finished_round(1, head_before=head, head_after=None))
    ended.readiness = MergeReadiness(head, MergeState.CLEAN, ChecksState.SUCCESS)

    assert stage.watcher(dry_run=True).poll() == PASSED

    first, second = stage.lines
    assert first.startswith(stage.line(round_, "would run (fix, for alice): review"))
    assert second == stage.line(ended, f"would end (for bob): merge (squash) at {head}")
    assert round_.writes() == ended.writes() == []


def test_what_is_skipped_is_not_read(tmp_path: Path) -> None:
    text = FIX_TEXT + '[people.bob]\nrespond = "off"\n'
    stage = shared_stage(tmp_path, text)
    off = stage.open(1, "bob")
    fork = stage.open(2, is_cross_repository=True)
    app = stage.open(3, "updates", author_is_bot=True)
    gone = stage.open(4, None)

    assert stage.watcher().poll() == PASSED

    assert stage.lines == [
        stage.line(off, 'skipped (for bob): respond is "off"'),
        stage.line(
            fork,
            "skipped (for alice): it comes from a fork; forks are not supported",
        ),
        stage.line(
            app,
            "skipped (for updates): opened by the app updates, which people lacks",
        ),
        stage.line(
            gone, "skipped (for a deleted account): opened by a deleted account"
        ),
    ]
    assert all(host.calls == [] for host in (off, fork, app, gone))


def test_a_named_app_gets_its_settings(tmp_path: Path) -> None:
    text = REVIEWERS + FIX_TEXT.partition("\n")[2].partition("[defaults]")[0]
    stage = shared_stage(tmp_path, text + '[people."updates[bot]"]\nrespond = "fix"\n')
    host = stage.open(1, "updates", author_is_bot=True)
    stage.watcher().poll()
    assert stage.lines == [stage.line(host, "no round (for updates): no review is due")]


def test_a_line_is_printed_again_only_when_it_changes(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path)
    host = stage.open()
    watcher = stage.watcher()
    watcher.poll()
    watcher.poll()
    assert len(stage.lines) == 1

    stage.set_team_file(FIX_TEXT.replace('"fix"', '"off"'))
    watcher.poll()
    assert stage.lines[1:] == [
        stage.line(host, 'skipped (for alice): respond is "off"')
    ]


INVALID = "reviewers = 1\n"


@pytest.mark.parametrize(
    ("text", "result", "said"),
    [
        (None, PASSED, f"has no {SETTINGS_PATH} on its default branch"),
        (INVALID, FAILED, "the settings file is invalid: reviewers: "),
        (
            "own_review = true\n" + FIX_TEXT,
            FAILED,
            "own_review is true, but this instance has no own review to run",
        ),
    ],
    ids=["missing", "invalid", "own review"],
)
def test_a_repository_without_usable_settings_has_one_line(
    tmp_path: Path, text: str | None, result: PollResult, said: str
) -> None:
    stage = shared_stage(tmp_path, text)
    host = due(stage)
    watcher = stage.watcher()

    assert [watcher.poll(), watcher.poll()] == [result, result]

    (line,) = stage.lines
    assert line.startswith(repository_line(stage, "")) and said in line
    assert host.calls == []

    # Once it is right, the pull requests have their lines; once wrong again,
    # the repository has its line again.
    stage.set_team_file(FIX_TEXT.replace('"fix"', '"off"'))
    assert watcher.poll() == PASSED
    stage.set_team_file(text)
    watcher.poll()
    assert [said in shown for shown in stage.lines] == [True, False, True]


def test_a_failed_listing_keeps_the_lines_and_the_others_go_on(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path)
    stage.configure({SHARED_REPOSITORY: 5, OTHER: 5})
    stage.set_team_file(FIX_TEXT, OTHER)
    first, second = stage.open(1), stage.open(2, repository="other")
    watcher = stage.watcher()
    watcher.poll()
    before = list(stage.lines)
    assert len(before) == 2

    listing = HostMethod.READ_REPOSITORY_PULL_REQUESTS
    stage.hosts.fail(listing, HostError("HTTP 502"), on_call=3)
    first.calls.clear()
    second.calls.clear()
    assert watcher.poll() == FAILED
    assert first.calls == [] and second.methods() == EXAMINATION

    # The line of what was not listed was kept, so it is not printed again.
    assert watcher.poll() == PASSED
    assert stage.lines == before


def test_a_repository_that_is_taken_out_is_not_touched_again(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path)
    stage.configure({SHARED_REPOSITORY: 5, OTHER: 5})
    host = stage.open()
    watcher = stage.watcher()
    watcher.poll()
    stage.configure({OTHER: 5})
    host.calls.clear()
    assert watcher.poll() == PASSED
    assert host.calls == []


def test_a_configuration_that_breaks_fails_the_poll_and_not_the_watcher(
    tmp_path: Path,
) -> None:
    stage = shared_stage(tmp_path)
    watcher = stage.watcher()
    stage.config_path.write_text("not toml [", encoding="utf-8")
    assert watcher.poll() == PollResult(failed=True, poll_seconds=None)
    stage.configure()
    assert watcher.poll() == PASSED
