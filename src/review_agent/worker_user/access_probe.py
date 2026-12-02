"""The probe run as the worker user: what can it reach? (design D7)

`python -m review_agent.worker_user.access_probe` reads a `ProbeRequest` from
stdin and prints a `ProbeAnswer`. review-agent decides from the answer.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from pydantic import BaseModel, ConfigDict


class ProbeRequest(BaseModel):
    """The paths to examine."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    paths: list[str]


class PathAccess(BaseModel):
    """What the probe's user can do with one path."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    path: str
    readable: bool
    writable: bool
    enterable: bool


class ProbeAnswer(BaseModel):
    """One `PathAccess` per path asked, in the order asked."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    paths: list[PathAccess]


def examine(path: str) -> PathAccess:
    """What this process's user can do with `path`.

    `readable`: a file that opens for reading, or a directory that lists.
    `writable`: `os.access` for writing. `enterable`: a directory with search
    permission. A path that does not exist or cannot be examined is false on
    all three.
    """
    target = Path(path)
    try:
        is_directory = target.is_dir()
        is_file = target.is_file()
    except OSError:
        # A path that cannot be examined is one the user cannot reach.
        return PathAccess(path=path, readable=False, writable=False, enterable=False)
    return PathAccess(
        path=path,
        readable=_can_read(target, is_directory=is_directory, is_file=is_file),
        writable=os.access(target, os.W_OK),
        enterable=is_directory and os.access(target, os.X_OK),
    )


def _can_read(target: Path, *, is_directory: bool, is_file: bool) -> bool:
    try:
        if is_directory:
            with os.scandir(target):
                return True
        if is_file:
            with target.open("rb"):
                return True
    except OSError:
        # Refused: that is the answer this probe exists to give.
        return False
    return False


def main() -> int:
    """The child: read the request from stdin, print the answer."""
    request = ProbeRequest.model_validate_json(sys.stdin.read())
    answer = ProbeAnswer(paths=[examine(path) for path in request.paths])
    print(answer.model_dump_json())
    return 0


if __name__ == "__main__":
    sys.exit(main())
