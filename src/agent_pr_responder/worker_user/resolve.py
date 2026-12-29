"""Decide which user runs the worker's commands, if any."""

from __future__ import annotations

from collections.abc import Callable, Mapping

from agent_pr_responder.errors import IsolationError
from agent_pr_responder.process import OsUser
from agent_pr_responder.worker_user.constants import ROOT_UID, WORKER_USER_VARIABLE


def resolve_worker_user(
    parent_env: Mapping[str, str],
    effective_uid: int,
    find_user: Callable[[str], OsUser | None],
) -> OsUser | None:
    """Return the worker user, or None on a plain machine.

    An empty value counts as not set. The six cases, in order:
    not root and not set gives None; root and not set, not root and set, a name
    no user has, and a user of uid 0 each raise; root and another user gives
    that user.

    Raises:
        IsolationError: the instance is half set up (see above).
    """
    name = parent_env.get(WORKER_USER_VARIABLE, "")
    is_root = effective_uid == ROOT_UID
    if not name:
        if is_root:
            raise IsolationError(
                f"running as root needs {WORKER_USER_VARIABLE}: name the user "
                "that runs the worker's commands (the container image sets it)"
            )
        return None
    if not is_root:
        raise IsolationError(
            f"{WORKER_USER_VARIABLE} is set to {name!r}, but agent-pr-responder is not "
            "root and cannot switch user: unset it, or run agent-pr-responder as root"
        )
    user = find_user(name)
    if user is None:
        raise IsolationError(
            f"{WORKER_USER_VARIABLE} names {name!r}, and this system has no such "
            "user: create it or correct the value"
        )
    if user.uid == ROOT_UID:
        raise IsolationError(
            f"{WORKER_USER_VARIABLE} names {name!r}, whose uid is {ROOT_UID}: "
            "the worker must not run as root; name an unprivileged user"
        )
    return user
