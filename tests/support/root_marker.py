"""One marker for tests whose premise is a permission root does not get."""

from __future__ import annotations

import os

import pytest

ROOT_UID = 0

# Root with `DAC_OVERRIDE` reads, writes and removes whatever its modes say.
skip_as_root = pytest.mark.skipif(
    os.geteuid() == ROOT_UID, reason="root ignores file modes (DAC_OVERRIDE)"
)
