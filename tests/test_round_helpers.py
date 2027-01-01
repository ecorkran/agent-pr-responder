from pathlib import Path

import pytest

from agent_pr_responder.errors import PushFailedError, WorkspaceError
from agent_pr_responder.process import SubprocessCommandRunner
from agent_pr_responder.round import (
    REASON_LIMIT,
    commit_message,
    hand_off_reason,
    needs_person_reason,
)
from agent_pr_responder.workspace import Workspace
from tests.support.dry_rounds import FINDINGS, answer

HOME = Path("/home/person")
STATE = HOME / ".local" / "state" / "agent-pr-responder"


def reason(message: str) -> str:
    return hand_off_reason(PushFailedError(message), STATE, HOME)


def test_reason_is_the_first_line() -> None:
    assert reason("git push failed\nhint: fetch first\n") == "git push failed"


def test_long_reason_is_cut() -> None:
    assert reason("x" * (REASON_LIMIT + 1)) == "x" * REASON_LIMIT


def test_reason_replaces_the_state_directory_then_home() -> None:
    message = f"cannot write {STATE}/clones/a: see {HOME}/.gitconfig"
    assert reason(message) == "cannot write {state}/clones/a: see ~/.gitconfig"


def test_reason_for_a_state_path_names_no_home_directory() -> None:
    result = reason(f"git worktree add in {STATE}/clones/a exited 128")
    assert "{state}/clones/a" in result
    assert str(HOME) not in result and "~" not in result


def test_reason_is_cut_after_the_paths_are_replaced() -> None:
    padding = "x" * (REASON_LIMIT - 10)
    assert reason(f"{padding} {STATE}") == f"{padding} {{state}}"


@pytest.mark.parametrize(
    ("count", "total", "expected"),
    [
        (1, 1, "1 of 1 finding needs a person"),
        (1, 3, "1 of 3 findings needs a person"),
        (2, 3, "2 of 3 findings need a person"),
    ],
)
def test_needs_person_reason(count: int, total: int, expected: str) -> None:
    assert needs_person_reason(count, total) == expected


def test_commit_message_lists_only_fixed_findings() -> None:
    message = commit_message(2, FINDINGS, answer(t1="fixed", t2="rejected"))
    assert message == (
        "fix: address review findings (agent-pr-responder round 2)\n\n"
        + FINDINGS[0].url
    )


def test_commit_message_has_a_line_for_each_fixed_finding() -> None:
    message = commit_message(1, FINDINGS, answer(t1="fixed", t2="fixed"))
    assert message.splitlines()[2:] == [FINDINGS[0].url, FINDINGS[1].url]


def test_commit_message_with_nothing_fixed_is_the_subject() -> None:
    message = commit_message(1, FINDINGS, answer(t1="needs_person", t2="rejected"))
    assert message == "fix: address review findings (agent-pr-responder round 1)"


@pytest.mark.parametrize("parent_env", [{}, {"HOME": ""}], ids=["absent", "empty"])
def test_workspace_needs_home(tmp_path: Path, parent_env: dict[str, str]) -> None:
    with pytest.raises(WorkspaceError, match="HOME"):
        Workspace(SubprocessCommandRunner(), tmp_path, lambda ref: "", parent_env, None)


def test_workspace_exposes_its_directories(tmp_path: Path) -> None:
    workspace = Workspace(
        SubprocessCommandRunner(), tmp_path, lambda ref: "", {"HOME": str(HOME)}, None
    )
    assert workspace.state_dir == tmp_path
    assert workspace.home == HOME
