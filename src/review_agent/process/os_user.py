"""An operating-system user, looked up in the system's user database."""

from __future__ import annotations

import pwd
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class OsUser:
    """One user of the machine: the ids a child is started with, and its home."""

    name: str
    uid: int
    gid: int
    home: Path


def find_os_user(name: str) -> OsUser | None:
    """Return the user called `name`, or None when the system has no such user."""
    try:
        entry = pwd.getpwnam(name)
    except KeyError:
        # An unknown name is an answer, not a failure: the caller decides (D3).
        return None
    return OsUser(
        name=entry.pw_name,
        uid=entry.pw_uid,
        gid=entry.pw_gid,
        home=Path(entry.pw_dir),
    )
