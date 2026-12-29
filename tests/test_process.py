import logging
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from agent_pr_responder.errors import (
    CommandDirectoryError,
    CommandOutputError,
    CommandStartError,
    CommandTimedOutError,
)
from agent_pr_responder.process import SubprocessCommandRunner, subprocess_runner

RUNNER = SubprocessCommandRunner()
TIMEOUT_SECONDS = 3
GONE_BOUND_SECONDS = 5.0
POLL_SECONDS = 0.1
PARENT_ONLY_VARIABLE = "AGENT_PR_RESPONDER_TEST_PARENT_ONLY"
PROMPT_RETURN_BOUND_SECONDS = 5.0
BACKGROUND_SLEEP_SECONDS = 30
PATCHED_REAP_SECONDS = 0.3
STDIN_BYTES = 4 * 1024 * 1024
LARGER_THAN_PIPE_BUFFER = 300_000


def python(code: str) -> list[str]:
    return [sys.executable, "-c", code]


def test_missing_program() -> None:
    with pytest.raises(CommandStartError, match="no-such-program-agent-pr-responder"):
        RUNNER.run(["no-such-program-agent-pr-responder"], timeout=5)


def test_env_replaces_parent_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(PARENT_ONLY_VARIABLE, "1")
    code = f"import os; print(os.environ.get({PARENT_ONLY_VARIABLE!r}, 'absent'))"
    result = RUNNER.run(python(code), timeout=5, env={"PATH": os.environ["PATH"]})
    assert result.stdout.strip() == "absent"


def read_pid(path: Path) -> int:
    if not path.exists():
        pytest.fail(f"the child never wrote {path}")
    return int(path.read_text())


def wait_until_gone(pid: int) -> None:
    deadline = time.monotonic() + GONE_BOUND_SECONDS
    while time.monotonic() < deadline:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            # The process is gone: this is the condition the test waits for.
            return
        time.sleep(POLL_SECONDS)
    pytest.fail(f"process {pid} still running {GONE_BOUND_SECONDS}s after timeout")


def test_timeout_kills_the_process_group(tmp_path: Path) -> None:
    pid_file = tmp_path / "grandchild.pid"
    code = (
        "import subprocess, sys, time\n"
        "g = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
        f"open({str(pid_file)!r}, 'w').write(str(g.pid))\n"
        "time.sleep(60)\n"
    )
    with pytest.raises(CommandTimedOutError, match="timed out"):
        RUNNER.run(python(code), timeout=TIMEOUT_SECONDS)
    wait_until_gone(read_pid(pid_file))


def test_timeout_with_pipes_held_open(tmp_path: Path) -> None:
    pid_file = tmp_path / "grandchild.pid"
    code = (
        "import subprocess, sys, time\n"
        "g = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'],"
        " start_new_session=True)\n"
        f"open({str(pid_file)!r}, 'w').write(str(g.pid))\n"
        "time.sleep(60)\n"
    )
    try:
        with pytest.raises(CommandTimedOutError):
            RUNNER.run(python(code), timeout=TIMEOUT_SECONDS)
    finally:
        os.kill(read_pid(pid_file), signal.SIGKILL)


def test_output_not_utf8() -> None:
    code = "import sys; sys.stdout.buffer.write(b'\\xff')"
    with pytest.raises(CommandOutputError):
        RUNNER.run(python(code), timeout=5)


def test_stdin_is_empty() -> None:
    result = RUNNER.run(python("import sys; print(repr(sys.stdin.read()))"), timeout=5)
    assert result.stdout.strip() == "''"


def test_success_returns_code_and_streams() -> None:
    code = "import sys; print('out'); print('err', file=sys.stderr); sys.exit(3)"
    result = RUNNER.run(python(code), timeout=5)
    assert (result.returncode, result.stdout, result.stderr) == (3, "out\n", "err\n")


def test_cwd_is_honoured(tmp_path: Path) -> None:
    result = RUNNER.run(
        python("import os; print(os.getcwd())"), timeout=5, cwd=tmp_path
    )
    assert Path(result.stdout.strip()).resolve() == tmp_path.resolve()


def test_missing_cwd_is_a_directory_error(tmp_path: Path) -> None:
    missing = tmp_path / "missing"
    with pytest.raises(CommandDirectoryError, match="missing"):
        RUNNER.run(python("pass"), timeout=5, cwd=missing)


def test_file_as_cwd_is_a_directory_error(tmp_path: Path) -> None:
    file = tmp_path / "file"
    file.write_text("x")
    with pytest.raises(CommandDirectoryError, match="file"):
        RUNNER.run(python("pass"), timeout=5, cwd=file)


def test_stdin_text_reaches_the_child_with_non_ascii() -> None:
    code = "import sys; sys.stdout.buffer.write(sys.stdin.buffer.read())"
    result = RUNNER.run(python(code), timeout=5, stdin_text="héllo → wörld")
    assert result.stdout == "héllo → wörld"


def test_large_stdin_read_late_arrives_whole() -> None:
    late_seconds = subprocess_runner.WAIT_SLICE_SECONDS * 5
    code = (
        f"import sys, time; time.sleep({late_seconds}); "
        "print(len(sys.stdin.buffer.read()))"
    )
    result = RUNNER.run(python(code), timeout=10, stdin_text="s" * STDIN_BYTES)
    assert result.stdout.strip() == str(STDIN_BYTES)


def background_then(command: str) -> list[str]:
    return ["sh", "-c", f"sleep {BACKGROUND_SLEEP_SECONDS} & echo $!; {command}"]


def assert_background_killed_promptly(command: str) -> str:
    started = time.monotonic()
    result = RUNNER.run(background_then(command), timeout=BACKGROUND_SLEEP_SECONDS * 2)
    elapsed = time.monotonic() - started
    assert elapsed < PROMPT_RETURN_BOUND_SECONDS, f"returned after {elapsed:.2f}s"
    wait_until_gone(int(result.stdout.splitlines()[0]))
    return result.stdout


def test_background_process_in_group_is_killed_after_normal_exit() -> None:
    stdout = assert_background_killed_promptly("echo done")
    assert stdout.splitlines()[1] == "done"


def test_background_process_killed_with_output_larger_than_pipe_buffer() -> None:
    stdout = assert_background_killed_promptly(
        f"head -c {LARGER_THAN_PIPE_BUFFER} /dev/zero | tr '\\0' x"
    )
    assert len(stdout.splitlines()[1]) == LARGER_THAN_PIPE_BUFFER


def test_process_outside_group_holding_pipes_is_a_timeout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(subprocess_runner, "REAP_TIMEOUT_SECONDS", PATCHED_REAP_SECONDS)
    pid_file = tmp_path / "outside.pid"
    code = (
        "import subprocess, sys\n"
        "g = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'],"
        " start_new_session=True)\n"
        f"open({str(pid_file)!r}, 'w').write(str(g.pid))\n"
    )
    started = time.monotonic()
    try:
        with pytest.raises(CommandTimedOutError, match="still holds"):
            RUNNER.run(python(code), timeout=BACKGROUND_SLEEP_SECONDS)
        elapsed = time.monotonic() - started
        assert elapsed < PROMPT_RETURN_BOUND_SECONDS, f"raised after {elapsed:.2f}s"
    finally:
        os.kill(read_pid(pid_file), signal.SIGKILL)


def test_interrupt_during_wait_kills_the_group_and_reraises(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    pid_file = tmp_path / "grandchild.pid"
    code = (
        "import subprocess, sys, time\n"
        "g = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
        f"open({str(pid_file)!r}, 'w').write(str(g.pid))\n"
        "time.sleep(60)\n"
    )
    seen: list[int] = []

    # A real Ctrl-C would reach pytest too; raising from the wait reproduces
    # what the runner sees without signalling the test process.
    def interrupted_wait(
        child: subprocess.Popen[bytes], program: str, timeout: float
    ) -> tuple[bytes, bytes]:
        seen.append(child.pid)
        deadline = time.monotonic() + GONE_BOUND_SECONDS
        while not pid_file.exists() and time.monotonic() < deadline:
            time.sleep(POLL_SECONDS)
        raise KeyboardInterrupt

    monkeypatch.setattr(subprocess_runner, "_wait", interrupted_wait)
    with pytest.raises(KeyboardInterrupt):
        RUNNER.run(python(code), timeout=60)
    wait_until_gone(read_pid(pid_file))
    wait_until_gone(seen[0])


def test_reap_is_bounded_when_the_child_survives(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    child = subprocess.Popen(
        python("import time; time.sleep(60)"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        start_new_session=True,
    )
    try:
        monkeypatch.setattr(
            subprocess_runner, "REAP_TIMEOUT_SECONDS", PATCHED_REAP_SECONDS
        )

        # SIGKILL cannot be ignored, so the kill is made to do nothing instead.
        def no_kill(pid: int, sig: int) -> None:
            return None

        monkeypatch.setattr(subprocess_runner.os, "killpg", no_kill)
        started = time.monotonic()
        with caplog.at_level(logging.ERROR):
            subprocess_runner._kill_and_reap(child)  # pyright: ignore[reportPrivateUsage]
        elapsed = time.monotonic() - started
        assert elapsed < PROMPT_RETURN_BOUND_SECONDS
        assert "not reaped" in caplog.text
    finally:
        child.kill()
        child.wait()
