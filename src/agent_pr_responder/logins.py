"""The one rule for comparing logins."""

from __future__ import annotations

from collections.abc import Sequence

# What a message calls the author of something whose account is gone.
DELETED_ACCOUNT = "a deleted account"

# What follows an app's name where GitHub shows it as an account. GraphQL leaves
# it out of an author's login.
BOT_SUFFIX = "[bot]"


def without_bot_suffix(login: str) -> str:
    """The login as GraphQL gives it, for an app written with or without `[bot]`."""
    if login.lower().endswith(BOT_SUFFIX):
        return login[: -len(BOT_SUFFIX)]
    return login


def login_in(login: str | None, logins: Sequence[str]) -> bool:
    """Return whether `login` is one of `logins`, ignoring case; False for None."""
    if login is None:
        return False
    lowered = login.lower()
    return any(lowered == candidate.lower() for candidate in logins)
