import os
from pathlib import Path

import pytest

from agent_pr_responder.workspace import build_git_args, state_dir

HOOKS = ["-c", f"core.hooksPath={os.devnull}", "-c", "core.fsmonitor=false"]
CREDENTIALS = [
    "-c",
    "credential.helper=",
    "-c",
    "credential.helper=!gh auth git-credential",
]
DEFAULT = Path.home() / ".local" / "state" / "agent-pr-responder"


def test_absolute_xdg_state_home(tmp_path: Path) -> None:
    assert (
        state_dir({"XDG_STATE_HOME": str(tmp_path)}) == tmp_path / "agent-pr-responder"
    )


@pytest.mark.parametrize(
    "env", [{"XDG_STATE_HOME": "relative/state"}, {"XDG_STATE_HOME": ""}, {}]
)
def test_relative_empty_or_unset_xdg_state_home(env: dict[str, str]) -> None:
    assert state_dir(env) == DEFAULT


@pytest.mark.parametrize(
    "arguments",
    [["worktree", "add", "x"], ["rev-parse", "HEAD"], ["--version"], ["add", "--all"]],
)
def test_local_calls_get_hook_settings_only(arguments: list[str]) -> None:
    assert build_git_args(arguments) == ["git", *HOOKS, *arguments]


@pytest.mark.parametrize(
    "arguments",
    [
        ["clone", "--bare", "url", "path"],
        ["fetch", "origin", "ref"],
        ["push", "origin", "abc:refs/heads/branch"],
    ],
)
def test_network_calls_get_the_credential_settings(arguments: list[str]) -> None:
    assert build_git_args(arguments) == ["git", *HOOKS, *CREDENTIALS, *arguments]
