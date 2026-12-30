import logging
import sys
from pathlib import Path

import pytest

from agent_pr_responder.errors import ChecksFailedError, SetupFailedError
from agent_pr_responder.round.command_outcome import CommandOutcome
from agent_pr_responder.round.round_commands import (
    own_review_ran,
    run_checks,
    run_own_review,
    run_setup,
)
from agent_pr_responder.workspace import Worktree
from agent_pr_responder.workspace.repository_env import (
    clone_repository_env,
    worktree_repository_env,
)
from tests.support.recording_runner import RecordingRunner, git_subcommand
from tests.support.round_setup import real_worktree, repository


def python(code: str) -> list[str]:
    return [sys.executable, "-c", code]


@pytest.fixture
def worktree(tmp_path: Path) -> Worktree:
    return real_worktree(tmp_path)[0]


def test_setup_absent_returns_none(worktree: Worktree) -> None:
    assert run_setup(worktree, repository(setup=None)) is None


def test_setup_passes(worktree: Worktree) -> None:
    outcome = run_setup(worktree, repository(setup=["true"]))
    assert outcome is not None and not outcome.failed


def test_setup_failure_names_command_and_output(worktree: Worktree) -> None:
    command = python("print('setup broke'); raise SystemExit(4)")
    with pytest.raises(SetupFailedError, match="exit 4") as raised:
        run_setup(worktree, repository(setup=command))
    assert "setup broke" in str(raised.value)
    assert "raise SystemExit(4)" in str(raised.value)


def checks(worktree: Worktree, *commands: list[str]) -> list[CommandOutcome]:
    outcomes: list[CommandOutcome] = []
    run_checks(worktree, repository(checks=list(commands)), 1, outcomes)
    return outcomes


def test_command_writing_a_tracked_file_is_a_problem(worktree: Worktree) -> None:
    first, second = checks(
        worktree,
        python("open('file.txt', 'w').write('changed')"),
        ["true"],
    )
    assert first.failed
    assert first.problem is not None
    assert "file.txt" in first.problem and "open('file.txt'" in first.problem
    # The second check is compared with the tree the first one left.
    assert not second.failed


def test_command_writing_an_unignored_file_is_a_problem(worktree: Worktree) -> None:
    (outcome,) = checks(worktree, python("open('new.txt', 'w').write('x')"))
    assert outcome.problem is not None and "new.txt" in outcome.problem


def test_command_writing_an_ignored_file_is_not_a_problem(worktree: Worktree) -> None:
    (worktree.path / ".gitignore").write_text("cache/\n")
    code = "import os; os.makedirs('cache'); open('cache/x', 'w').write('x')"
    (outcome,) = checks(worktree, python(code))
    assert not outcome.failed


def test_clone_change_raises_and_stops(worktree: Worktree, tmp_path: Path) -> None:
    config = worktree.clone_path / "config"
    marker = tmp_path / "second-ran"
    edit_config = python(f"open({str(config)!r}, 'a').write('[x]\\n\\ty = 1\\n')")
    second = python(f"open({str(marker)!r}, 'w').write('ran')")
    outcomes: list[CommandOutcome] = []
    with pytest.raises(ChecksFailedError, match="changed the clone: config"):
        run_checks(worktree, repository(checks=[edit_config, second]), 1, outcomes)
    assert outcomes == []
    assert not marker.exists()


PRINT_ARGUMENTS = "import sys; print(sys.argv[1:]); raise SystemExit(int(sys.argv[1]))"


def own_review(worktree: Worktree, code: int, timeout: float = 30) -> CommandOutcome:
    command = [
        sys.executable,
        "-c",
        PRINT_ARGUMENTS,
        str(code),
        "{worktree}",
        "--diff",
        "{head}..{change}",
    ]
    return run_own_review(worktree, command, timeout)


def test_own_review_placeholders_are_replaced(worktree: Worktree) -> None:
    (worktree.path / "file.txt").write_text("fixed\n")
    outcome = own_review(worktree, 0)
    assert str(worktree.path) in outcome.output
    assert f"{worktree.head_sha}.." in outcome.output
    assert "{change}" not in outcome.output


@pytest.mark.parametrize(
    ("code", "ran"), [(0, True), (2, True), (1, False), (3, False)]
)
def test_own_review_exit_codes(worktree: Worktree, code: int, ran: bool) -> None:
    outcome = own_review(worktree, code)
    assert outcome.exit_code == code
    assert own_review_ran(outcome) is ran


def test_own_review_timeout_did_not_run(worktree: Worktree) -> None:
    outcome = run_own_review(worktree, python("import time; time.sleep(10)"), 0.5)
    assert outcome.problem is not None and outcome.exit_code is None
    assert not own_review_ran(outcome)


def test_every_check_runs_when_the_first_fails(worktree: Worktree) -> None:
    outcomes = checks(worktree, ["false"], ["true"])
    assert [outcome.failed for outcome in outcomes] == [True, False]


def test_check_problems_are_recorded(worktree: Worktree) -> None:
    outcomes: list[CommandOutcome] = []
    section = repository(
        checks=[
            python("import time; time.sleep(10)"),
            ["no-such-program-agent-pr-responder"],
            python("import sys; sys.stdout.buffer.write(b'\\xff')"),
        ],
        command_timeout_seconds=1,
    )
    run_checks(worktree, section, 1, outcomes)
    assert all(outcome.failed and outcome.problem for outcome in outcomes)
    assert [outcome.exit_code for outcome in outcomes] == [None, None, None]


def test_environment_cwd_and_progress_lines(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    runner = RecordingRunner()
    worktree, _ = real_worktree(tmp_path, runner)
    with caplog.at_level(logging.INFO, logger="agent_pr_responder"):
        run_setup(worktree, repository(setup=["true"]))
        checks(worktree, ["true"], ["false"])
    commands = [call for call in runner.calls if call.argv[0] != "git"]
    assert [call.argv for call in commands] == [["true"], ["true"], ["false"]]
    for call in commands:
        assert call.env == worktree.env
        assert call.cwd == worktree.path
    clone_env = {**worktree.env, **clone_repository_env(worktree.clone_path)}
    worktree_env = {
        **worktree.env,
        **worktree_repository_env(
            worktree.admin_dir, worktree.clone_path, worktree.path, tmp_path / "index"
        ),
    }
    for call in runner.git_calls():
        if git_subcommand(call) == "for-each-ref":
            assert call.env == clone_env
        else:
            assert call.env == worktree_env
    assert "setup: true: started" in caplog.text
    assert "setup: true: passed" in caplog.text
    assert "check: false: failed (exit 1)" in caplog.text


MODEL_ENV = {"MODEL_SIGN_IN": "a-secret-value"}


def test_only_the_own_review_gets_the_models_sign_in(tmp_path: Path) -> None:
    runner = RecordingRunner()
    worktree, _ = real_worktree(tmp_path, runner, MODEL_ENV)
    section = repository(setup=["true", "setup"], checks=[["true", "check"]])

    run_setup(worktree, section)
    run_own_review(worktree, ["true", "review"], 10)
    run_checks(worktree, section, 1, [])

    having = [
        call.argv
        for call in runner.calls
        if call.env is not None and MODEL_ENV.keys() & call.env.keys()
    ]
    assert having == [["true", "review"]]


def test_a_review_that_fails_does_not_name_the_models_sign_in(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    worktree, _ = real_worktree(tmp_path, None, MODEL_ENV)

    with caplog.at_level(logging.INFO):
        missing = run_own_review(worktree, ["no-such-command"], 10)
        too_slow = run_own_review(worktree, ["sleep", "5"], 0.05)

    assert missing.failed and too_slow.failed
    for text in (missing.problem, too_slow.problem, caplog.text):
        assert text and MODEL_ENV["MODEL_SIGN_IN"] not in text
