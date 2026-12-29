"""Fixtures more than one test module uses."""

import signal
from collections.abc import Generator

import pytest

import agent_pr_responder.cli as cli
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.workspace import Workspace

REAL_WORKER_USER_MARKER = "real_worker_user"


def pytest_configure(config: pytest.Config) -> None:
    """Register the marker that keeps a test's own worker-user resolution."""
    config.addinivalue_line(
        "markers",
        f"{REAL_WORKER_USER_MARKER}: the test uses the command line's own "
        "worker-user resolution and startup check, not the suite's stub",
    )


@pytest.fixture(autouse=True)
def plain_round_workspace(
    request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Give `respond` and `watch` no worker user, so the suite passes as root."""
    if request.node.get_closest_marker(REAL_WORKER_USER_MARKER) is not None:
        return

    def plain(runner: CommandRunner) -> Workspace:
        return cli._workspace(runner)  # pyright: ignore[reportPrivateUsage]

    monkeypatch.setattr(cli, "_round_workspace", plain)


@pytest.fixture
def restored_sigterm() -> Generator[None]:
    """Put the `SIGTERM` handler back after a test that may replace it."""
    previous = signal.getsignal(signal.SIGTERM)
    yield
    signal.signal(signal.SIGTERM, previous)
