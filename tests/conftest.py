"""Fixtures more than one test module uses."""

import signal
from collections.abc import Generator

import pytest


@pytest.fixture
def restored_sigterm() -> Generator[None]:
    """Put the `SIGTERM` handler back after a test that may replace it."""
    previous = signal.getsignal(signal.SIGTERM)
    yield
    signal.signal(signal.SIGTERM, previous)
