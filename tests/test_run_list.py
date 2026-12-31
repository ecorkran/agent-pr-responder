"""The `list` mode over whole polls (slice 110 design, D7)."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from agent_pr_responder.errors import (
    CommandTimedOutError,
    HostWriteError,
    WorkerError,
)
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.host.port import ChecksState, MergeReadiness, MergeState
from agent_pr_responder.listing.list_comment import find_list_comment
from agent_pr_responder.listing.list_record import ListRecord, ListState
from agent_pr_responder.listing.list_verdict import ListVerdict
from agent_pr_responder.listing.run_list import UNFINISHED_REASON
from agent_pr_responder.round_record import RoundState
from agent_pr_responder.work_limit import STARTS_FILE
from agent_pr_responder.worker import WorkerCallKind
from tests.support.end_rounds import finished_round
from tests.support.host_setup import add_review, recorded_rounds, seed_record
from tests.support.list_answers import list_step
from tests.support.recording_host import WRITE_METHODS, HostMethod, RecordingHost
from tests.support.recording_runner import RecordingRunner
from tests.support.round_helpers import open_thread
from tests.support.run_stage import recorded_round
from tests.support.scripted_worker import Step, answer_message, write
from tests.support.shared_text import SHARED_REPOSITORY
from tests.support.shared_watch import (
    FIX_TEXT,
    LIST_TEXT,
    MERGE_TEXT,
    SharedStage,
    pushed,
    rounds_of,
    shared_stage,
)

FIVE_HOURS = 5 * 60 * 60
COMMENT_WRITES = {HostMethod.CREATE_COMMENT, HostMethod.UPDATE_COMMENT}


@pytest.fixture
def stage(tmp_path: Path) -> SharedStage:
    return shared_stage(tmp_path, LIST_TEXT)


def due(stage: SharedStage, number: int = 1, **verdicts: str) -> RecordingHost:
    """A pull request with a review of these findings, and the worker's answer."""
    host = stage.open(number)
    review(stage, host, **(verdicts or {"T1": "real"}))
    return host


def review(stage: SharedStage, host: RecordingHost, **verdicts: str) -> None:
    """Another review; the threads that are still open are findings again."""
    add_review(host, f"PRR_{len(host.reviews) + 1}")
    host.threads += [open_thread(thread_id) for thread_id in verdicts]
    everything = {thread.id: "real" for thread in host.threads} | verdicts
    stage.worker.steps.append(list_step(**everything))


def record_of(host: RecordingHost) -> ListRecord:
    found = find_list_comment(host.comments, host.participants)
    assert found is not None
    return found.record


def test_a_due_review_is_judged_in_one_comment_and_nothing_else(
    stage: SharedStage,
) -> None:
    host = due(stage, T1="real", T2="not_real", T3="needs_person")

    assert not stage.watcher().poll().failed

    record = record_of(host)
    assert (record.state, record.review_id) == (ListState.DONE, "PRR_1")
    assert record.head == host.pull_request.head_sha
    assert {f.thread_id: f.verdict for f in record.findings} == {
        "T1": ListVerdict.REAL,
        "T2": ListVerdict.NOT_REAL,
        "T3": ListVerdict.NEEDS_PERSON,
    }
    assert host.comments[0].author_is_bot
    # Written before the model runs, and again with the result.
    writes = [call.method for call in host.writes()]
    assert writes == [HostMethod.CREATE_COMMENT, HostMethod.UPDATE_COMMENT]
    assert not any(thread.is_resolved for thread in host.threads)
    assert not pushed(stage, 1)
    assert stage.worker.kinds == [WorkerCallKind.LIST]
    assert stage.starts.count(SHARED_REPOSITORY) == 1
    # No token that can push was asked for.
    assert {purpose for _, purpose in stage.reached} == {TokenPurpose.LIST}
    line, report = stage.lines
    assert line.startswith(stage.line(host, "list (for alice): review PRR_1 by"))
    assert "1 of 3 to fix" in report


def test_the_same_review_is_not_judged_twice(stage: SharedStage) -> None:
    host = due(stage)
    watcher = stage.watcher()
    watcher.poll()
    host.calls.clear()
    assert not watcher.poll().failed
    assert host.writes() == [] and len(stage.worker.prompts) == 1
    # Without a due review the threads are not read.
    assert HostMethod.READ_REVIEW_THREADS not in host.methods()
    assert stage.lines[-1] == stage.line(
        host,
        "no round (for alice): no review is due; the list comment names review PRR_1",
    )


def test_a_new_review_edits_the_comment(stage: SharedStage) -> None:
    host = due(stage)
    watcher = stage.watcher()
    watcher.poll()
    review(stage, host, T2="not_real")
    watcher.poll()
    assert len(host.comments) == 1
    record = record_of(host)
    assert record.review_id == "PRR_2"
    assert [f.thread_id for f in record.findings] == ["T1", "T2"]


def test_nothing_to_answer_posts_nothing_the_first_time(stage: SharedStage) -> None:
    host = stage.open()
    add_review(host)
    watcher = stage.watcher()
    assert not watcher.poll().failed and not watcher.poll().failed
    assert host.writes() == [] and stage.worker.prompts == []
    assert stage.lines == [
        stage.line(
            host,
            "no round (for alice): review PRR_1 by reviewer left nothing to answer",
        )
    ]


def test_nothing_left_is_said_in_the_comment_there_is(stage: SharedStage) -> None:
    host = due(stage)
    watcher = stage.watcher()
    watcher.poll()
    host.threads.clear()
    add_review(host, "PRR_2")
    watcher.poll()
    record = record_of(host)
    assert (record.state, record.review_id) == (ListState.DONE, "PRR_2")
    assert record.findings == ()
    assert "Nothing is left to answer" in host.comments[0].body
    assert len(stage.worker.prompts) == 1
    assert stage.starts.count(SHARED_REPOSITORY) == 1


def test_a_first_write_that_fails_costs_nothing_and_is_tried_again(
    stage: SharedStage,
) -> None:
    host = due(stage)
    host.fail(HostMethod.CREATE_COMMENT, HostWriteError("HTTP 502"))
    watcher = stage.watcher()
    assert watcher.poll().failed
    assert stage.worker.prompts == [] and stage.starts.count(SHARED_REPOSITORY) == 0
    assert not watcher.poll().failed
    assert record_of(host).state is ListState.DONE


@pytest.mark.parametrize("had_comment", [False, True])
def test_a_start_that_cannot_be_counted_puts_the_comment_back(
    stage: SharedStage, monkeypatch: pytest.MonkeyPatch, had_comment: bool
) -> None:
    host = due(stage)
    watcher = stage.watcher()
    if had_comment:
        watcher.poll()
        review(stage, host, T2="real")
    before = host.comments[0].body if had_comment else None

    def refuse(self: Path, target: Path) -> Path:
        raise PermissionError(f"cannot replace {target}")

    asked = len(stage.worker.prompts)
    with monkeypatch.context() as patch:
        patch.setattr(Path, "replace", refuse)
        assert watcher.poll().failed

    assert len(stage.worker.prompts) == asked
    if had_comment:
        assert host.comments[0].body == before
    else:
        assert record_of(host).review_id is None
        assert "No review has been judged yet." in host.comments[0].body

    # The review is still due.
    assert not watcher.poll().failed
    assert record_of(host).review_id == f"PRR_{len(host.reviews)}"
    assert len(host.comments) == 1


def test_a_fetch_that_fails_leaves_the_review_due(stage: SharedStage) -> None:
    host = due(stage)
    origin = stage.local.origin
    away = origin.with_name("away")
    origin.rename(away)
    watcher = stage.watcher()
    assert watcher.poll().failed
    assert host.writes() == [] and stage.worker.prompts == []
    assert stage.starts.count(SHARED_REPOSITORY) == 0

    away.rename(origin)
    assert not watcher.poll().failed
    assert record_of(host).state is ListState.DONE


Failing = Callable[[SharedStage], str]


def worker_fails(stage: SharedStage) -> str:
    stage.worker.steps[0] = Step(raises=WorkerError("the worker gave no message"))
    return "the worker gave no message"


def never_valid(stage: SharedStage) -> str:
    stage.worker.steps[:] = [Step("no answer"), Step("still none")]
    return "the worker's answer was not valid twice"


def edits(stage: SharedStage) -> str:
    message = stage.worker.steps[0].message
    stage.worker.steps[0] = Step(message, write("file.txt", "changed\n"))
    return "the worker changed files, and it was only to judge"


def commits(stage: SharedStage) -> str:
    def commit(path: Path) -> None:
        clone = stage.local.paths.clone
        (clone / "refs" / "heads" / "made").write_text(
            (clone / "refs" / "heads" / "main").read_text("utf-8")
            if (clone / "refs" / "heads" / "main").exists()
            else f"{stage.local.head}\n",
            "utf-8",
        )

    stage.worker.steps[0] = Step(stage.worker.steps[0].message, commit)
    return "the worker changed the clone"


@pytest.mark.parametrize("failing", [worker_fails, never_valid, edits, commits])
def test_a_failure_is_the_reviews_result(stage: SharedStage, failing: Failing) -> None:
    host = due(stage)
    message = failing(stage)
    watcher = stage.watcher()

    assert watcher.poll().failed

    record = record_of(host)
    assert (record.state, record.review_id) == (ListState.FAILED, "PRR_1")
    assert record.failure is not None and record.failure.startswith(message)
    calls = len(stage.worker.prompts)
    assert not watcher.poll().failed
    assert len(stage.worker.prompts) == calls


def test_a_thread_that_cannot_be_used_is_the_reviews_result(
    stage: SharedStage,
) -> None:
    host = due(stage)
    thread = host.threads[0]
    host.threads[0] = type(thread)(
        thread.id, False, False, thread.path, 1, thread.comments, True
    )
    assert stage.watcher().poll().failed
    failure = record_of(host).failure
    assert failure is not None and "has more than" in failure
    assert stage.worker.prompts == []


@pytest.mark.parametrize("killed", [True, False], ids=["killed", "last write"])
def test_a_run_that_did_not_finish_counts_as_failed_after_its_age(
    stage: SharedStage, killed: bool
) -> None:
    host = due(stage)
    watcher = stage.watcher()
    if killed:
        stage.worker.steps[0] = Step(raises=KeyboardInterrupt())
        with pytest.raises(KeyboardInterrupt):
            watcher.poll()
    else:
        error = CommandTimedOutError("gh timed out")
        host.fail(HostMethod.UPDATE_COMMENT, error)
        assert watcher.poll().failed
    assert record_of(host).state is ListState.STARTED

    assert not watcher.poll().failed
    assert record_of(host).state is ListState.STARTED
    assert stage.lines[-1].endswith("review PRR_1 is recorded as being judged")

    stage.clock.advance(FIVE_HOURS)
    assert not watcher.poll().failed
    record = record_of(host)
    assert (record.state, record.failure) == (ListState.FAILED, UNFINISHED_REASON)
    assert len(stage.worker.prompts) == 1

    # The next review is judged as ever.
    stage.worker.steps[1:] = []
    review(stage, host, T2="real")
    watcher.poll()
    assert record_of(host).state is ListState.DONE


def test_at_the_limit_a_review_waits(stage: SharedStage) -> None:
    stage.configure({SHARED_REPOSITORY: 1})
    first, second = due(stage, 1), stage.open(2)
    review(stage, second, T2="real")
    watcher = stage.watcher()
    watcher.poll()
    assert record_of(first).state is ListState.DONE
    assert second.writes() == []
    assert "no round (for alice): the daily limit of 1 jobs" in stage.lines[-1]


def test_a_crashed_round_is_closed_and_then_the_review_judged(
    stage: SharedStage,
) -> None:
    host = due(stage)
    seed_record(host, recorded_round(1, RoundState.STARTED))
    watcher = stage.watcher()
    assert not watcher.poll().failed
    # It may still run: nothing is done until it is old enough.
    assert host.writes() == []
    assert "round 1 is still recorded as started" in stage.lines[-1]

    stage.clock.advance(FIVE_HOURS)
    assert not watcher.poll().failed
    assert rounds_of(host) == [RoundState.HANDED_TO_PERSON]
    assert record_of(host).state is ListState.DONE


def test_a_crashed_round_is_closed_at_the_limit_too(stage: SharedStage) -> None:
    host = due(stage)
    seed_record(host, recorded_round(1, RoundState.STARTED))
    stage.clock.advance(FIVE_HOURS)
    stage.configure({SHARED_REPOSITORY: 1})
    stage.local.paths.state_dir.mkdir()
    stage.watcher().poll()
    review(stage, host, T2="real")
    host.comments.clear()
    seed_record(host, recorded_round(2, RoundState.STARTED))
    calls = len(stage.worker.prompts)
    stage.watcher().poll()
    assert rounds_of(host) == [RoundState.HANDED_TO_PERSON]
    assert len(stage.worker.prompts) == calls


def test_a_change_to_list_after_the_last_round_ends_nothing(
    tmp_path: Path,
) -> None:
    """With fixes and merging on, the end rule would have merged it."""
    stage = shared_stage(tmp_path, MERGE_TEXT.replace('"fix"', '"list"'))
    host = stage.open()
    head = host.pull_request.head_sha
    seed_record(host, finished_round(1, head_before=head, head_after=None))
    host.readiness = MergeReadiness(head, MergeState.CLEAN, ChecksState.SUCCESS)
    stage.watcher().poll()
    assert host.writes() == [] and recorded_rounds(host)[0].outcome is None


def test_a_change_to_fix_makes_a_round_due_for_the_same_review(
    stage: SharedStage,
) -> None:
    host = due(stage)
    watcher = stage.watcher()
    watcher.poll()
    listed = host.comments[0]
    stage.set_team_file(FIX_TEXT)
    stage.worker.steps.append(Step(answer_message(T1=("rejected", "No."))))
    watcher.poll()
    assert rounds_of(host) == [RoundState.FINISHED]
    assert host.comments[0] == listed


def test_a_list_starts_no_setup_review_or_check_and_reaches_no_push(
    tmp_path: Path,
) -> None:
    """Over everything a list does, only git runs, and only one comment is written."""
    runner = RecordingRunner()
    keys = 'setup = ["false"]\nchecks = [["false"]]\nround_limit = 1\n'
    stage = shared_stage(tmp_path, LIST_TEXT + keys, runner)
    host = due(stage)
    assert not stage.watcher().poll().failed
    assert {call.argv[0] for call in runner.calls} == {"git"}
    assert not any("push" in call.argv for call in runner.calls)
    written = {call.method for call in host.calls if call.method in WRITE_METHODS}
    assert written == COMMENT_WRITES


def test_one_repositorys_broken_count_leaves_the_comment_alone(
    stage: SharedStage,
) -> None:
    host = due(stage)
    stage.local.paths.state_dir.mkdir()
    (stage.local.paths.state_dir / STARTS_FILE).write_text("[", encoding="utf-8")
    assert stage.watcher().poll().failed
    assert host.writes() == [] and stage.worker.prompts == []
