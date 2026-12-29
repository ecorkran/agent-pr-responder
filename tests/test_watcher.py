"""`Watcher.poll` when nothing fails: what it examines, runs and prints."""

from collections.abc import Callable
from dataclasses import replace
from datetime import timedelta
from pathlib import Path

import pytest

from agent_pr_responder.config import load_config, merge_method_hint
from agent_pr_responder.host.port import (
    ChecksState,
    MergeReadiness,
    MergeState,
    PullRequestState,
)
from agent_pr_responder.respond_report import render_respond_report
from agent_pr_responder.round import CRASHED_ROUND_REASON, RoundRun, run_round
from agent_pr_responder.round_record import OutcomeResult, RoundState, Verdict
from agent_pr_responder.squadron_marker import pull_request_key
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.terminal_escape import escape_control_characters
from agent_pr_responder.watch import PollResult
from agent_pr_responder.watch import watcher as watcher_module
from tests.support.host_setup import (
    add_review,
    answer_threads,
    recorded_rounds,
    seed_record,
)
from tests.support.recording_host import HostCall, HostMethod
from tests.support.round_helpers import NOW
from tests.support.run_stage import recorded_round
from tests.support.watch_stage import (
    EXAMINATION,
    POLL_SECONDS,
    REPOSITORY_KEY,
    watch_line,
    watch_stage,
)
from tests.support.workspace_setup import REF

OTHER_REF = replace(REF, repository="other", number=2)
OTHER_KEY = f"{REF.host}/{REF.owner}/{OTHER_REF.repository}"
ENTERPRISE_KEY = "ghe.example/owner/name"
# The first review `add_review` gives a pull request, as the watcher names it.
DUE = "review PRR_1 by reviewer, submitted 2026-11-30T00:00:00Z"
LISTED = HostCall(HostMethod.LIST_OPEN_PULL_REQUESTS, (REF.host,))


def collecting[**P](
    function: Callable[P, RoundRun], runs: list[RoundRun]
) -> Callable[P, RoundRun]:
    """`function`, with each of its results also added to `runs`."""

    def call(*args: P.args, **kwargs: P.kwargs) -> RoundRun:
        runs.append(function(*args, **kwargs))
        return runs[-1]

    return call


def record_runs(monkeypatch: pytest.MonkeyPatch) -> list[RoundRun]:
    """Collect what each of the watcher's calls of `run_round` returns."""
    runs: list[RoundRun] = []
    monkeypatch.setattr(watcher_module, "run_round", collecting(run_round, runs))
    return runs


def test_no_due_review_is_examined_each_poll_and_printed_once(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    watcher = stage.watcher()
    first = watcher.poll()
    stage.clock.advance(POLL_SECONDS)
    second = watcher.poll()
    assert first == second == PollResult(failed=False, poll_seconds=POLL_SECONDS)
    identified = HostCall(HostMethod.IDENTIFY_OPERATOR, (REF.host,))
    assert stage.hosts.calls == [LISTED, identified] * 2
    assert host.methods() == EXAMINATION * 2
    assert stage.lines == [watch_line(host, "no round: no review is due")]


def test_a_crashed_round_is_closed_and_not_returned_to(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    old = NOW - timedelta(hours=5)
    seed_record(host, recorded_round(1, RoundState.STARTED, old))
    watcher = stage.watcher()
    assert not watcher.poll().failed
    (closed,) = recorded_rounds(host)
    assert closed.state is RoundState.HANDED_TO_PERSON
    assert closed.reason == CRASHED_ROUND_REASON
    assert stage.lines[0] == watch_line(host, "run: round 1 will be closed as crashed")
    stage.lines.clear()
    writes = len(host.writes())
    assert not watcher.poll().failed
    assert stage.lines == [watch_line(host, "no round: round 1 was handed to a person")]
    assert len(host.writes()) == writes


def test_a_due_review_with_nothing_to_answer_gets_one_finished_round(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runs = record_runs(monkeypatch)
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    add_review(host)
    watcher = stage.watcher()
    assert not watcher.poll().failed
    (run,) = runs
    decision, report = stage.lines
    assert decision == watch_line(host, f"run: {DUE}")
    assert report == render_respond_report(run).removesuffix("\n")
    assert not report.endswith("\n")
    (finished,) = recorded_rounds(host)
    assert finished.state is RoundState.FINISHED
    assert finished.verdicts == {}
    assert stage.worker.prompts == []
    stage.lines.clear()
    # Slice 104, D1: a round that pushed nothing ends the loop, so the second
    # poll applies the end rule instead of printing "no round".
    head = host.pull_request.head_sha
    host.readiness = MergeReadiness(head, MergeState.CLEAN, ChecksState.SUCCESS)
    watcher.poll()
    hint = merge_method_hint(REPOSITORY_KEY, stage.config)
    assert stage.lines == [watch_line(host, f"end: ready at {head}; {hint}")]
    assert len(runs) == 1
    (ended,) = recorded_rounds(host)
    assert ended.outcome is not None
    assert ended.outcome.result is OutcomeResult.READY


def test_two_due_pull_requests_get_rounds_in_the_listing_order(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    # Added with the higher number first: the order is the listing's.
    first = stage.hosts.add(replace(REF, number=7))
    second = stage.hosts.add(replace(REF, number=3))
    pairs = [(first, "T_first"), (second, "T_second")]
    for host, thread_id in pairs:
        add_review(host)
        answer_threads(host, stage.worker, {thread_id: "rejected"})
    assert not stage.watcher().poll().failed
    first_prompt, second_prompt = stage.worker.prompts
    assert "T_first" in first_prompt
    assert "T_second" in second_prompt
    first_line, first_report, second_line, second_report = stage.lines
    assert first_line == watch_line(first, f"run: {DUE}")
    assert second_line == watch_line(second, f"run: {DUE}")
    assert first.pull_request.url in first_report
    assert second.pull_request.url in second_report
    for host, thread_id in pairs:
        resolved = [
            call.arguments
            for call in host.writes()
            if call.method is HostMethod.RESOLVE_THREAD
        ]
        assert resolved == [(thread_id,)]
        (finished,) = recorded_rounds(host)
        assert finished.state is RoundState.FINISHED
        assert finished.verdicts == {thread_id: Verdict.REJECTED}


def test_a_repository_with_no_section_is_listed_and_not_read(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    unconfigured = stage.hosts.add(OTHER_REF)
    add_review(unconfigured)
    assert not stage.watcher().poll().failed
    assert unconfigured.calls == []
    assert stage.hosts.calls == [LISTED]
    assert stage.lines == []


def test_a_key_in_another_letter_case_is_examined(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path, "GitHub.com/OWNER/NAME")
    host = stage.hosts.add(PullRequestRef(REF.host, "Owner", "Name", 1))
    assert not stage.watcher().poll().failed
    assert host.methods() == EXAMINATION
    assert stage.lines == [watch_line(host, "no round: no review is due")]


def test_a_pull_request_from_a_fork_gets_no_round(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    host.pull_request = replace(host.pull_request, is_cross_repository=True)
    add_review(host)
    assert not stage.watcher().poll().failed
    url = host.pull_request.url
    refusal = f"{url} comes from a fork; forks are not supported"
    assert stage.lines == [watch_line(host, f"no round: {refusal}")]
    assert host.writes() == []


def test_a_control_character_from_the_host_is_escaped(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    login = "other\x1b[2J"
    host.pull_request = replace(host.pull_request, author_login=login)
    stage.watcher().poll()
    (printed,) = stage.lines
    assert "\x1b" not in printed
    assert f"was opened by {escape_control_characters(login)}," in printed


def test_a_dry_run_prints_once_and_runs_no_round(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runs = record_runs(monkeypatch)
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    add_review(host)
    answer_threads(host, stage.worker, {"T1": "rejected"})
    watcher = stage.watcher(dry_run=True)
    first = watcher.poll()
    stage.clock.advance(POLL_SECONDS)
    second = watcher.poll()
    assert not first.failed
    assert not second.failed
    assert stage.lines == [watch_line(host, f"would run: {DUE}")]
    assert runs == []
    assert host.writes() == []
    assert stage.worker.prompts == []


def test_a_squadron_review_by_the_operator_is_due(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    marked = f"<!-- squadron-finding: {pull_request_key(REF)} sha=abc id=1 -->"
    add_review(host, author=host.operator.login, first_comment_body=marked)

    stage.watcher(dry_run=True).poll()

    (line,) = stage.lines
    assert "would run: " in line and "PRR_1" in line


def test_a_closed_pull_request_is_forgotten(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    host = stage.hosts.add(REF)
    watcher = stage.watcher()
    watcher.poll()
    host.pull_request = replace(host.pull_request, state=PullRequestState.CLOSED)
    watcher.poll()
    assert host.methods() == EXAMINATION
    host.pull_request = replace(host.pull_request, state=PullRequestState.OPEN)
    watcher.poll()
    # The same line twice: the second only because the first was forgotten.
    assert stage.lines == [watch_line(host, "no round: no review is due")] * 2


def test_a_changed_interval_is_in_the_next_result(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path)
    watcher = stage.watcher()
    assert watcher.poll().poll_seconds == POLL_SECONDS
    stage.configure(REPOSITORY_KEY, poll_seconds=60)
    assert watcher.poll().poll_seconds == 60


def test_a_removed_section_is_no_longer_examined(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path, REPOSITORY_KEY, OTHER_KEY)
    kept = stage.hosts.add(REF)
    removed = stage.hosts.add(OTHER_REF)
    watcher = stage.watcher()
    watcher.poll()
    stage.configure(REPOSITORY_KEY)
    watcher.poll()
    assert kept.methods() == EXAMINATION * 2
    assert removed.methods() == EXAMINATION


def test_announce_prints_one_line_for_each_host(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path, OTHER_KEY, ENTERPRISE_KEY, REPOSITORY_KEY)
    stage.watcher().announce(load_config(stage.config))
    assert stage.lines == [
        f"watching ghe.example: {ENTERPRISE_KEY}",
        f"watching github.com: {REPOSITORY_KEY}, {OTHER_KEY}",
    ]
    assert stage.hosts.calls == []


def test_each_configured_host_is_listed_once_in_sorted_order(tmp_path: Path) -> None:
    stage = watch_stage(tmp_path, OTHER_KEY, ENTERPRISE_KEY, REPOSITORY_KEY)
    stage.watcher().poll()
    assert [call.arguments for call in stage.hosts.calls] == [
        ("ghe.example",),
        (REF.host,),
    ]
