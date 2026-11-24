import os
import signal
import sys
import time
from pathlib import Path

import pytest

from review_agent.errors import (
    CommandOutputError,
    CommandStartError,
    CommandTimedOutError,
)
from review_agent.process import SubprocessCommandRunner

RUNNER = SubprocessCommandRunner()
TIMEOUT_SECONDS = 3
GONE_BOUND_SECONDS = 5.0
POLL_SECONDS = 0.1
PARENT_ONLY_VARIABLE = "REVIEW_AGENT_TEST_PARENT_ONLY"


def python(code: str) -> list[str]:
    return [sys.executable, "-c", code]


def test_missing_program() -> None:
    with pytest.raises(CommandStartError, match="no-such-program-review-agent"):
        RUNNER.run(["no-such-program-review-agent"], timeout=5)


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
