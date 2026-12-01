"""The one rule for comparing logins."""

from __future__ import annotations

from collections.abc import Sequence

# What a message calls the author of something whose account is gone.
DELETED_ACCOUNT = "a deleted account"


def login_in(login: str | None, logins: Sequence[str]) -> bool:
    """Return whether `login` is one of `logins`, ignoring case; False for None."""
    if login is None:
        return False
    lowered = login.lower()
    return any(lowered == candidate.lower() for candidate in logins)
