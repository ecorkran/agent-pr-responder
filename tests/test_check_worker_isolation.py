"""check_worker_isolation with scripted probe answers, the real probe child,
and Workspace.check_isolation."""

from __future__ import annotations

import os
import pwd
import subprocess
import sys
from pathlib import Path

import pytest

from agent_pr_responder.errors import (
    CommandStartError,
    CommandTimedOutError,
    IsolationError,
)
from agent_pr_responder.process import CommandResult, OsUser, find_os_user
from agent_pr_responder.worker_user.access_probe import (
    PathAccess,
    ProbeAnswer,
    ProbeRequest,
)
from agent_pr_responder.worker_user.check_isolation import check_worker_isolation
from agent_pr_responder.worker_user.constants import (
    ACCESS_PROBE_MODULE,
    WORKER_USER_CHILD_TIMEOUT_SECONDS,
)
from agent_pr_responder.workspace import build_isolated_env
from agent_pr_responder.workspace.workspace_paths import jobs_dir
from tests.support.recording_runner import RecordingRunner
from tests.support.replaying_runner import (
    ExpectedCall,
    RecordedCall,
    ReplayingCommandRunner,
)
from tests.support.root_marker import skip_as_root
from tests.support.workspace_setup import LocalWorkspace, local_workspace

PROBE_ARGV = [sys.executable, "-I", "-m", ACCESS_PROBE_MODULE]
WORKER = OsUser("worker", 10001, 10001, Path("/home/worker"))
CONFIG = Path("/root/.config/agent-pr-responder/config.toml")
HOME = Path("/root")
STATE = Path("/var/lib/agent-pr-responder")
NONE = (False, False, False)
STATE_OK = (True, False, True)


def current_user() -> OsUser:
    user = find_os_user(pwd.getpwuid(os.getuid()).pw_name)
    assert user is not None
    return user


def answer(
    access: dict[Path, tuple[bool, bool, bool]],
    stdout: str | None = None,
    replaceable: frozenset[Path] = frozenset(),
) -> ExpectedCall:
    """A probe's reply: (readable, writable, enterable) for each path, and
    the paths the worker could move aside."""
    body = ProbeAnswer(
        paths=[
            PathAccess(
                path=str(path),
                readable=r,
                writable=w,
                enterable=e,
                replaceable=path in replaceable,
            )
            for path, (r, w, e) in access.items()
        ]
    ).model_dump_json()
    return ExpectedCall(PROBE_ARGV, CommandResult(0, stdout or body, ""))


def isolated(tmp_path: Path) -> dict[str, str]:
    return build_isolated_env(
        {"PATH": "/bin", "GH_TOKEN": "secret"}, tmp_path, tmp_path / "git", WORKER
    )


def check(
    tmp_path: Path,
    call: ExpectedCall,
    hidden: list[Path],
    shared: list[Path],
) -> ReplayingCommandRunner:
    runner = ReplayingCommandRunner([call])
    check_worker_isolation(runner, WORKER, isolated(tmp_path), hidden, shared)
    return runner


def test_all_clear_returns_and_the_request_lists_every_path(tmp_path: Path) -> None:
    runner = check(
        tmp_path,
        answer({HOME: NONE, CONFIG: NONE, STATE: STATE_OK}),
        [HOME, CONFIG],
        [STATE],
    )
    (call,) = runner.calls
    assert call.stdin_text is not None
    assert ProbeRequest.model_validate_json(call.stdin_text).paths == [
        str(HOME),
        str(CONFIG),
        str(STATE),
    ]
    assert call.run_as == WORKER
    assert call.timeout == WORKER_USER_CHILD_TIMEOUT_SECONDS


def test_the_probe_environment_is_the_isolated_one(tmp_path: Path) -> None:
    runner = check(tmp_path, answer({HOME: NONE, STATE: STATE_OK}), [HOME], [STATE])
    env = runner.calls[0].env
    assert env == isolated(tmp_path)
    assert env is not None and "GH_TOKEN" not in env


def test_a_readable_configuration_file_is_refused_by_name(tmp_path: Path) -> None:
    with pytest.raises(IsolationError, match=str(CONFIG)) as caught:
        check(
            tmp_path,
            answer({HOME: NONE, CONFIG: (True, False, False), STATE: STATE_OK}),
            [HOME, CONFIG],
            [STATE],
        )
    assert "read" in str(caught.value)


def test_an_enterable_home_alone_is_refused(tmp_path: Path) -> None:
    with pytest.raises(IsolationError, match=str(HOME)) as caught:
        check(
            tmp_path,
            answer({HOME: (False, False, True), STATE: STATE_OK}),
            [HOME],
            [STATE],
        )
    assert "enter" in str(caught.value)


def test_a_readable_gh_config_directory_is_refused(tmp_path: Path) -> None:
    gh_dir = Path("/open/gh")
    with pytest.raises(IsolationError, match="/open/gh"):
        check(
            tmp_path,
            answer({HOME: NONE, gh_dir: (True, False, True), STATE: STATE_OK}),
            [HOME, gh_dir],
            [STATE],
        )


@pytest.mark.parametrize(
    ("access", "words"),
    [((True, False, False), "cannot enter"), ((True, True, True), "can write")],
    ids=["not-enterable", "writable"],
)
def test_the_state_directory_must_be_enterable_and_not_writable(
    tmp_path: Path, access: tuple[bool, bool, bool], words: str
) -> None:
    with pytest.raises(IsolationError, match=str(STATE)) as caught:
        check(tmp_path, answer({HOME: NONE, STATE: access}), [HOME], [STATE])
    assert words in str(caught.value)


def test_a_state_directory_the_worker_can_move_aside_is_refused(
    tmp_path: Path,
) -> None:
    call = answer({HOME: NONE, STATE: STATE_OK}, replaceable=frozenset({STATE}))
    with pytest.raises(IsolationError, match=str(STATE)) as caught:
        check(tmp_path, call, [HOME], [STATE])
    assert "replace" in str(caught.value)


def test_a_sign_in_the_worker_can_move_aside_is_refused(tmp_path: Path) -> None:
    call = answer(
        {HOME: NONE, CONFIG: NONE, STATE: STATE_OK}, replaceable=frozenset({CONFIG})
    )
    with pytest.raises(IsolationError, match=str(CONFIG)) as caught:
        check(tmp_path, call, [HOME, CONFIG], [STATE])
    assert "replace" in str(caught.value)


def test_a_non_zero_exit_carries_the_end_of_stderr(tmp_path: Path) -> None:
    call = ExpectedCall(PROBE_ARGV, CommandResult(2, "", "boom\nthe end"))
    with pytest.raises(IsolationError, match="the end") as caught:
        check(tmp_path, call, [HOME], [STATE])
    assert "exited 2" in str(caught.value)


@pytest.mark.parametrize("stdout", ["not json", '{"paths": [{"path": "x"}]}'])
def test_an_answer_that_is_not_the_model_is_refused(
    tmp_path: Path, stdout: str
) -> None:
    call = ExpectedCall(PROBE_ARGV, CommandResult(0, stdout, "the end"))
    with pytest.raises(IsolationError, match="the end"):
        check(tmp_path, call, [HOME], [STATE])


def test_an_answer_for_other_paths_is_refused(tmp_path: Path) -> None:
    with pytest.raises(IsolationError, match="did not answer"):
        check(tmp_path, answer({HOME: NONE}), [HOME], [STATE])


@pytest.mark.parametrize(
    "error", [CommandStartError("no start"), CommandTimedOutError("too long")]
)
def test_a_start_error_and_a_timeout_are_refused(
    tmp_path: Path, error: CommandStartError | CommandTimedOutError
) -> None:
    call = ExpectedCall(PROBE_ARGV, error=error)
    with pytest.raises(IsolationError, match=str(error)) as caught:
        check(tmp_path, call, [HOME], [STATE])
    assert caught.value.__cause__ is error


def run_probe(paths: list[Path]) -> ProbeAnswer:
    """The real child as the current user, from a directory it does not import."""
    completed = subprocess.run(
        PROBE_ARGV,
        input=ProbeRequest(paths=[str(path) for path in paths]).model_dump_json(),
        capture_output=True,
        text=True,
        check=True,
    )
    assert completed.stderr == ""
    return ProbeAnswer.model_validate_json(completed.stdout)


def test_the_real_probe_reports_a_file_a_missing_path_and_a_directory(
    tmp_path: Path,
) -> None:
    file = tmp_path / "file"
    file.write_text("x", "utf-8")
    missing = tmp_path / "missing"
    found = {
        access.path: access for access in run_probe([file, missing, tmp_path]).paths
    }
    assert (found[str(file)].readable, found[str(file)].enterable) == (True, False)
    assert found[str(file)].writable
    assert found[str(missing)] == PathAccess(
        path=str(missing),
        readable=False,
        writable=False,
        enterable=False,
        replaceable=True,
    )
    assert found[str(file)].replaceable
    directory = found[str(tmp_path)]
    assert (directory.readable, directory.writable, directory.enterable) == (
        True,
        True,
        True,
    )


@skip_as_root
def test_the_real_probe_cannot_replace_a_path_under_root_owned_directories() -> None:
    (system, top) = run_probe([Path("/usr/bin"), Path("/")]).paths
    assert (system.replaceable, top.replaceable) == (False, False)


@skip_as_root
def test_the_real_probe_reports_a_file_of_mode_000_as_unreadable(
    tmp_path: Path,
) -> None:
    locked = tmp_path / "locked"
    locked.write_text("x", "utf-8")
    locked.chmod(0)
    (access,) = run_probe([locked]).paths
    assert (access.readable, access.writable, access.enterable) == NONE


def test_workspace_without_a_worker_user_checks_nothing(tmp_path: Path) -> None:
    runner = RecordingRunner()
    local = local_workspace(tmp_path, runner)
    runner.calls.clear()
    local.workspace.check_isolation([HOME])
    assert runner.calls == []
    assert not local.paths.state_dir.exists()


def test_workspace_makes_the_shared_directories_before_the_probe(
    tmp_path: Path,
) -> None:
    existed: list[tuple[bool, bool]] = []
    requests: list[ProbeRequest] = []
    holder: list[LocalWorkspace] = []

    def as_user(call: RecordedCall) -> CommandResult:
        state = holder[0].paths.state_dir
        existed.append((state.is_dir(), jobs_dir(state).is_dir()))
        assert call.stdin_text is not None
        requests.append(ProbeRequest.model_validate_json(call.stdin_text))
        result = answer({HOME: NONE, state: STATE_OK, jobs_dir(state): STATE_OK}).result
        assert result is not None
        return result

    runner = RecordingRunner(as_user=as_user)
    local = local_workspace(tmp_path, runner, worker_user=current_user())
    holder.append(local)
    assert not local.paths.state_dir.exists()
    local.workspace.check_isolation([HOME])
    assert existed == [(True, True)]
    state = local.paths.state_dir
    asked = [str(path) for path in (HOME, state, jobs_dir(state))]
    assert requests == [ProbeRequest(paths=asked)]


def test_a_jobs_directory_the_worker_can_write_is_refused(tmp_path: Path) -> None:
    holder: list[LocalWorkspace] = []

    def as_user(call: RecordedCall) -> CommandResult:
        state = holder[0].paths.state_dir
        result = answer({state: STATE_OK, jobs_dir(state): (True, True, True)}).result
        assert result is not None
        return result

    holder.append(
        local_workspace(
            tmp_path, RecordingRunner(as_user=as_user), worker_user=current_user()
        )
    )

    with pytest.raises(IsolationError, match="can write .*/state/jobs"):
        holder[0].workspace.check_isolation([])
