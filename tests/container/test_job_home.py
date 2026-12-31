"""The home of a shared instance's job, with a real worker user (slice 110, D10)."""

from __future__ import annotations

from pathlib import Path

import pytest

from agent_pr_responder.process import OsUser
from agent_pr_responder.work_limit import STARTS_FILE, JobKind, WorkStarts
from agent_pr_responder.worker_user.remove_open_files import OPEN_DIRECTORIES
from agent_pr_responder.workspace import Worktree
from tests.container.support import shared_workspace
from tests.support.round_helpers import fixed_clock
from tests.support.workspace_setup import locked_worktree, pull_request

TIMEOUT_SECONDS = 30
MODEL_VARIABLE, HOST_VARIABLE = "TEST_MODEL_KEY", "GH_TOKEN"
MODEL_ENV = {MODEL_VARIABLE: "model-key-of-a-test"}


def run(worktree: Worktree, script: str, *, model: bool = False) -> tuple[int, str]:
    result = worktree.run(
        ["sh", "-c", script], timeout=TIMEOUT_SECONDS, with_model_env=model
    )
    return result.returncode, result.stdout + result.stderr


def test_nothing_a_job_leaves_is_there_in_the_next(
    worker_user: OsUser, state_parent: Path
) -> None:
    local = shared_workspace(state_parent, worker_user, MODEL_ENV)
    for _ in range(2):
        with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
            assert run(worktree, 'ls -A "$HOME" "$TMPDIR"') == (
                0,
                f"{local.paths.job.home}:\ntmp\n\n{local.paths.job.temporary}:\n",
            )
            left = 'echo x > "$HOME/.profile" && echo x > "$(mktemp)"'
            assert run(worktree, left) == (0, "")
            assert run(worktree, 'ls -A "$HOME" | wc -l')[1].strip() == "2"
        assert not local.paths.job.directory.exists()


@pytest.mark.parametrize("directory", OPEN_DIRECTORIES)
def test_nothing_is_left_where_everybody_may_write(
    worker_user: OsUser, state_parent: Path, directory: str
) -> None:
    local = shared_workspace(state_parent, worker_user, MODEL_ENV)
    left, roots = Path(directory, "left-by-a-job"), Path(directory, "of-root")
    roots.write_text("stays\n", "utf-8")
    try:
        with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
            assert run(worktree, f"mkdir {left} && echo x > {left}/file") == (0, "")
        with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
            assert not left.exists()
        assert roots.exists()
    finally:
        roots.unlink()


def test_a_job_cannot_read_another_repositorys_clone(
    worker_user: OsUser, state_parent: Path
) -> None:
    local = shared_workspace(state_parent, worker_user, MODEL_ENV)
    other = local.paths.clones_dir / "other.git"
    other.mkdir(parents=True)
    (other / "HEAD").write_text("ref: refs/heads/main\n", "utf-8")
    WorkStarts(local.paths.state_dir, fixed_clock).add("r", "url", JobKind.ROUND)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert run(worktree, "git log --oneline")[0] == 0
        for path in (other / "HEAD", local.paths.state_dir / STARTS_FILE):
            returncode, output = run(worktree, f"cat '{path}'")
            assert returncode != 0 and "Permission denied" in output


@pytest.mark.parametrize("name", ["gitconfig", "index", "gh/hosts.yml", "new.txt"])
def test_the_worker_writes_its_home_and_nothing_else_of_its_job(
    worker_user: OsUser, state_parent: Path, name: str
) -> None:
    local = shared_workspace(state_parent, worker_user, MODEL_ENV)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        worktree.tree_id()
        target = local.paths.job.directory / name
        returncode, output = run(worktree, f"echo x >> '{target}'")
        assert returncode != 0 and "Permission denied" in output
        moved, output = run(worktree, 'mv "$HOME" "$HOME-away"')
        assert moved != 0 and "Permission denied" in output


def test_who_sees_the_models_sign_in_and_the_hosts(
    worker_user: OsUser, state_parent: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv(HOST_VARIABLE, "host-token-of-a-test")
    monkeypatch.setenv(MODEL_VARIABLE, MODEL_ENV[MODEL_VARIABLE])
    monkeypatch.setenv("CLAUDE_CODE_OAUTH_TOKEN", "a-persons-sign-in")
    local = shared_workspace(state_parent, worker_user, MODEL_ENV)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        # The setup and check commands are run like the first, the worker and the
        # own review like the second.
        _, plain = run(worktree, "env")
        _, with_model = run(worktree, "env", model=True)
    for shown in (plain, with_model):
        assert HOST_VARIABLE not in shown and "host-token-of-a-test" not in shown
        assert "CLAUDE_CODE_OAUTH_TOKEN" not in shown
    assert MODEL_VARIABLE not in plain
    assert f"{MODEL_VARIABLE}={MODEL_ENV[MODEL_VARIABLE]}\n" in with_model
