"""Load test of the subprocess layer: large output on both pipes, in bound.

A child writing more than a pipe buffer to stdout and stderr deadlocks a
runner that reads one stream at a time; this asserts it finishes in time.
"""

import sys
import time

from agent_pr_responder.process import SubprocessCommandRunner

OUTPUT_BYTES = 8 * 1024 * 1024
TIME_BOUND_SECONDS = 10.0


def test_large_output_on_both_streams_within_bound() -> None:
    code = (
        "import sys\n"
        f"sys.stdout.write('o' * {OUTPUT_BYTES})\n"
        f"sys.stderr.write('e' * {OUTPUT_BYTES})\n"
    )
    started = time.perf_counter()
    result = SubprocessCommandRunner().run(
        [sys.executable, "-c", code], timeout=TIME_BOUND_SECONDS
    )
    elapsed = time.perf_counter() - started
    assert result.returncode == 0
    assert len(result.stdout) == OUTPUT_BYTES
    assert len(result.stderr) == OUTPUT_BYTES
    assert elapsed < TIME_BOUND_SECONDS, f"run took {elapsed:.2f}s"


def test_large_stdin_echoed_within_bound() -> None:
    code = "import sys; sys.stdout.buffer.write(sys.stdin.buffer.read())"
    text = "i" * OUTPUT_BYTES
    started = time.perf_counter()
    result = SubprocessCommandRunner().run(
        [sys.executable, "-c", code], timeout=TIME_BOUND_SECONDS, stdin_text=text
    )
    elapsed = time.perf_counter() - started
    assert result.returncode == 0
    assert result.stdout == text
    assert elapsed < TIME_BOUND_SECONDS, f"run took {elapsed:.2f}s"
