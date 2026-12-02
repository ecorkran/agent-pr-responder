"""The Dockerfile's `gh` version is the one the tests are recorded against."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCKERFILE = ROOT / "Dockerfile"
GH_VERSION_FIXTURE = ROOT / "tests" / "fixtures" / "gh-version.txt"
BANNER_VERSION = re.compile(r"gh version (\d+\.\d+\.\d+)")
ARG_VERSION = re.compile(r"^ARG GH_VERSION=(\S+)\s*$", re.MULTILINE)


@pytest.mark.skipif(
    not DOCKERFILE.exists(),
    reason="the Dockerfile is not in the test image: .dockerignore keeps it out",
)
def test_the_dockerfile_installs_the_gh_version_the_tests_are_recorded_against() -> (
    None
):
    banner = GH_VERSION_FIXTURE.read_text(encoding="utf-8").splitlines()[0]
    match = BANNER_VERSION.match(banner)
    assert match is not None, f"not a gh version banner: {banner!r}"
    declared = ARG_VERSION.findall(DOCKERFILE.read_text(encoding="utf-8"))
    assert declared == [match.group(1)]
