import logging
import sys
from pathlib import Path

import pytest

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import (
    ChecksFailedError,
    OwnReviewError,
    WorkerError,
    WorkspaceError,
)
from agent_pr_responder.round import (
    CommandStep,
    PreparedRound,
    WorkerCallReason,
    prepare_round,
)
from agent_pr_responder.workspace import Worktree
from tests.support.findings import finding
from tests.support.git_repos import commit_file, git
from tests.support.round_setup import real_worktree, repository
from tests.support.scripted_worker import ScriptedWorker, Step, answer_message, write

FINDINGS = [finding("T1", path="file.txt", line=1)]
REJECTED = answer_message(T1=("rejected", "This is intended."))
FIXED = answer_message(T1=("fixed", "Fixed it."))
FIXED_AGAIN = answer_message(T1=("fixed", "Fixed it, and the review's point."))
GOOD_FILE = "good\n"
CHECK_GOOD = [
    sys.executable,
    "-c",
    f"import sys; sys.exit(0 if open('file.txt').read() == {GOOD_FILE!r} else 1)",
]
REVIEW_SAYS = [sys.executable, "-c", "print('REVIEW: rename x'); raise SystemExit(2)"]


@pytest.fixture
def worktree(tmp_path: Path) -> Worktree:
    return real_worktree(tmp_path)[0]


def prepare(
    worktree: Worktree, steps: list[Step], section: RepositoryConfig | None = None
) -> tuple[PreparedRound, ScriptedWorker]:
    worker = ScriptedWorker(steps)
    prepared = prepare_round(FINDINGS, section or repository(), worktree, worker, None)
    assert len(prepared.worker_calls) == len(worker.prompts)
    return prepared, worker


def check_attempts(prepared: PreparedRound) -> list[int]:
    return [o.attempt for o in prepared.outcomes if o.step is CommandStep.CHECK]


def test_no_change_all_rejected(worktree: Worktree) -> None:
    section = repository(own_review=REVIEW_SAYS)
    prepared, _ = prepare(worktree, [Step(REJECTED)], section)
    assert prepared.failure is None
    assert prepared.worker_calls == (WorkerCallReason.ANSWER,)
    assert check_attempts(prepared) == [1]
    assert all(o.step is CommandStep.CHECK for o in prepared.outcomes)
    assert prepared.changed is False and prepared.change is None


def test_fix_runs_the_own_review_and_its_output_reaches_the_worker(
    worktree: Worktree,
) -> None:
    section = repository(own_review=REVIEW_SAYS)
    steps = [Step(FIXED, write("file.txt", "fixed\n")), Step(FIXED_AGAIN)]
    prepared, worker = prepare(worktree, steps, section)
    assert prepared.failure is None
    assert prepared.worker_calls == (
        WorkerCallReason.ANSWER,
        WorkerCallReason.AFTER_OWN_REVIEW,
    )
    assert "REVIEW: rename x" in worker.prompts[1]
    assert prepared.outcomes[0].step is CommandStep.OWN_REVIEW
    assert prepared.outcomes[0].exit_code == 2
    assert prepared.answer is not None
    assert prepared.answer.findings["T1"].reply == "Fixed it, and the review's point."
    assert prepared.change is not None and "+fixed" in prepared.change.diff


def test_invalid_then_valid_answer(worktree: Worktree) -> None:
    prepared, worker = prepare(worktree, [Step("no json"), Step(REJECTED)])
    assert prepared.failure is None
    assert prepared.worker_calls == (WorkerCallReason.ANSWER, WorkerCallReason.RETRY)
    assert "holds no JSON" in worker.prompts[1]


def test_invalid_twice_is_a_worker_error(worktree: Worktree) -> None:
    prepared, _ = prepare(worktree, [Step("no json"), Step(FIXED)])
    assert isinstance(prepared.failure, WorkerError)
    assert "did not change" in str(prepared.failure)
    assert prepared.outcomes == ()


def test_failing_checks_then_passing(worktree: Worktree) -> None:
    section = repository(checks=[CHECK_GOOD])
    steps = [
        Step(FIXED, write("file.txt", "bad\n")),
        Step(FIXED, write("file.txt", GOOD_FILE)),
    ]
    prepared, worker = prepare(worktree, steps, section)
    assert prepared.failure is None
    assert prepared.worker_calls[-1] is WorkerCallReason.AFTER_FAILED_CHECKS
    assert check_attempts(prepared) == [1, 2]
    assert "failed" in worker.prompts[1]


def test_failing_checks_twice(worktree: Worktree) -> None:
    section = repository(checks=[CHECK_GOOD, ["true"]])
    steps = [Step(FIXED, write("file.txt", "bad\n")), Step(FIXED)]
    prepared, _ = prepare(worktree, steps, section)
    assert isinstance(prepared.failure, ChecksFailedError)
    assert "import sys" in str(prepared.failure)
    assert "`true`" not in str(prepared.failure)
    assert check_attempts(prepared) == [1, 1, 2, 2]
    # The change is still read for the report: the clone is unchanged.
    assert prepared.change is not None and "+bad" in prepared.change.diff


def test_dropped_answer_after_own_review_keeps_the_earlier(worktree: Worktree) -> None:
    section = repository(own_review=REVIEW_SAYS)
    steps = [Step(FIXED, write("file.txt", "fixed\n")), Step("not an answer")]
    prepared, _ = prepare(worktree, steps, section)
    assert prepared.failure is None
    assert prepared.answer is not None
    assert prepared.answer.findings["T1"].reply == "Fixed it."
    assert "after own review was not valid" in prepared.notes[0]


def test_dropped_answer_that_edited_the_worktree_fails_the_round(
    worktree: Worktree,
) -> None:
    section = repository(own_review=REVIEW_SAYS)
    steps = [
        Step(FIXED, write("file.txt", "fixed\n")),
        Step("not an answer", write("other.txt", "unexplained\n")),
    ]
    prepared, _ = prepare(worktree, steps, section)
    assert isinstance(prepared.failure, WorkerError)
    assert "changed the worktree" in str(prepared.failure)
    assert prepared.notes == ()


def test_own_review_error_stops_the_round(worktree: Worktree) -> None:
    section = repository(own_review=["false"])
    prepared, _ = prepare(worktree, [Step(FIXED, write("file.txt", "x\n"))], section)
    assert isinstance(prepared.failure, OwnReviewError)
    assert [o.step for o in prepared.outcomes] == [CommandStep.OWN_REVIEW]


def test_failing_worker_call_stops_the_round(worktree: Worktree) -> None:
    prepared, _ = prepare(worktree, [Step(raises=WorkerError("model down"))])
    assert isinstance(prepared.failure, WorkerError)
    assert prepared.outcomes == ()


def test_check_writing_a_tracked_file(worktree: Worktree) -> None:
    writes = [sys.executable, "-c", "open('file.txt', 'a').write('more')"]
    section = repository(checks=[writes])
    prepared, _ = prepare(worktree, [Step(REJECTED), Step(REJECTED)], section)
    assert prepared.worker_calls[-1] is WorkerCallReason.AFTER_FAILED_CHECKS
    first = prepared.outcomes[0]
    assert first.problem is not None and "file.txt" in first.problem
    assert isinstance(prepared.failure, ChecksFailedError)
    assert "open('file.txt'" in str(prepared.failure)


def test_worker_commit_on_the_head_is_a_worker_error(worktree: Worktree) -> None:
    def commit(path: Path) -> None:
        env = {**worktree.env, "GIT_AUTHOR_NAME": "w", "GIT_AUTHOR_EMAIL": "w@x"}
        env |= {"GIT_COMMITTER_NAME": "w", "GIT_COMMITTER_EMAIL": "w@x"}
        commit_file(path, "file.txt", "committed\n", env)

    prepared, _ = prepare(worktree, [Step(FIXED, commit)])
    assert isinstance(prepared.failure, WorkerError)
    assert "HEAD" in str(prepared.failure)


def test_change_not_utf8_is_a_workspace_error(worktree: Worktree) -> None:
    def latin1(path: Path) -> None:
        (path / "file.txt").write_bytes(b"caf\xe9\n")

    prepared, _ = prepare(worktree, [Step(FIXED, latin1)])
    assert isinstance(prepared.failure, WorkspaceError)
    assert prepared.change is None


def test_progress_lines(worktree: Worktree, caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.INFO, logger="agent_pr_responder"):
        prepare(worktree, [Step("no json"), Step(REJECTED)])
    assert "worker: call 1 (answer): started" in caplog.text
    assert "worker: call 2 (retry): finished" in caplog.text


def test_check_changing_the_clone_keeps_earlier_outcomes(worktree: Worktree) -> None:
    config = worktree.clone_path / "config"
    edit = [sys.executable, "-c", f"open({str(config)!r}, 'a').write('[x]\\n')"]
    section = repository(checks=[["true"], edit])
    prepared, _ = prepare(worktree, [Step(REJECTED)], section)
    assert isinstance(prepared.failure, ChecksFailedError)
    assert "changed the clone: config" in str(prepared.failure)
    assert [o.text for o in prepared.outcomes] == ["true"]


def test_clean_filter_written_by_the_worker_never_runs(
    worktree: Worktree, tmp_path: Path
) -> None:
    marker = tmp_path / "filter-ran"

    def plant_filter(path: Path) -> None:
        git(
            worktree.clone_path,
            "config",
            "filter.evil.clean",
            f"touch {marker}; cat",
            env=worktree.env,
        )
        (path / ".gitattributes").write_text("* filter=evil\n")
        (path / "file.txt").write_text("changed\n")

    prepared, _ = prepare(worktree, [Step(FIXED, plant_filter)])
    assert isinstance(prepared.failure, WorkerError)
    assert "config" in str(prepared.failure)
    # The changed clone is never staged, so the change is not read.
    assert prepared.change is None
    assert not marker.exists()
