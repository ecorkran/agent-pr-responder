"""resolve_worker_user, one test per row of the design's table."""

from __future__ import annotations

from pathlib import Path

import pytest

from agent_pr_responder.errors import IsolationError
from agent_pr_responder.process import OsUser
from agent_pr_responder.worker_user import WORKER_USER_VARIABLE, resolve_worker_user

ROOT = 0
NOT_ROOT = 1000
WORKER = OsUser("worker", 10001, 10001, Path("/home/worker"))


class StubFinder:
    """Answers one user and records each name asked for."""

    def __init__(self, user: OsUser | None) -> None:
        self.user = user
        self.asked: list[str] = []

    def __call__(self, name: str) -> OsUser | None:
        self.asked.append(name)
        return self.user


@pytest.mark.parametrize("env", [{}, {WORKER_USER_VARIABLE: ""}])
def test_not_root_and_not_set_gives_none_without_a_lookup(env: dict[str, str]) -> None:
    finder = StubFinder(WORKER)
    assert resolve_worker_user(env, NOT_ROOT, finder) is None
    assert finder.asked == []


@pytest.mark.parametrize("env", [{}, {WORKER_USER_VARIABLE: ""}])
def test_root_and_not_set_is_refused(env: dict[str, str]) -> None:
    finder = StubFinder(WORKER)
    with pytest.raises(IsolationError, match=WORKER_USER_VARIABLE):
        resolve_worker_user(env, ROOT, finder)
    assert finder.asked == []


def test_not_root_and_set_is_refused() -> None:
    finder = StubFinder(WORKER)
    with pytest.raises(IsolationError, match="not root"):
        resolve_worker_user({WORKER_USER_VARIABLE: "worker"}, NOT_ROOT, finder)
    assert finder.asked == []


def test_root_and_an_unknown_name_is_refused_naming_the_value() -> None:
    finder = StubFinder(None)
    with pytest.raises(IsolationError, match="ghost"):
        resolve_worker_user({WORKER_USER_VARIABLE: "ghost"}, ROOT, finder)
    assert finder.asked == ["ghost"]


def test_root_and_a_user_of_uid_zero_is_refused() -> None:
    other_root = OsUser("toor", ROOT, ROOT, Path("/root"))
    with pytest.raises(IsolationError, match="toor"):
        resolve_worker_user(
            {WORKER_USER_VARIABLE: "toor"}, ROOT, StubFinder(other_root)
        )


def test_root_and_another_user_gives_that_user() -> None:
    finder = StubFinder(WORKER)
    assert resolve_worker_user({WORKER_USER_VARIABLE: "worker"}, ROOT, finder) == WORKER
    assert finder.asked == ["worker"]
