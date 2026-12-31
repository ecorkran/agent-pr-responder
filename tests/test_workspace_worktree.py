import fcntl
import logging
import shutil
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

import pytest

import agent_pr_responder.workspace.end_run as end_run_module
from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.process import CommandResult, OsUser, SubprocessCommandRunner
from agent_pr_responder.workspace import Worktree
from agent_pr_responder.workspace.workspace_paths import lock_path
from tests.support.git_repos import commit_file, git
from tests.support.recording_runner import git_subcommand
from tests.support.replaying_runner import RecordedCall
from tests.support.workspace_setup import (
    LocalWorkspace,
    local_workspace,
    locked_worktree,
    pull_request,
)


def lock_is_free(local: LocalWorkspace) -> bool:
    with lock_path(local.paths.state_dir).open("a") as handle:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            # Another holder has it: the answer is "not free".
            return False
        return True


def assert_cleaned_up(local: LocalWorkspace) -> None:
    assert not local.paths.worktree.exists()
    assert not local.paths.marker.exists()
    assert lock_is_free(local)


@pytest.fixture
def local(tmp_path: Path) -> LocalWorkspace:
    return local_workspace(tmp_path)


def test_worktree_lifecycle(local: LocalWorkspace) -> None:
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert worktree.path == local.paths.worktree
        assert git(worktree.path, "rev-parse", "HEAD", env=local.env).strip() == (
            local.head
        )
        assert local.paths.marker.exists()
    branches = git(
        local.paths.clone, "for-each-ref", "--format=%(refname)", "refs/heads"
    )
    assert branches.split() == ["refs/heads/main"]
    assert_cleaned_up(local)


def test_unregistered_leftover_worktree_is_replaced(local: LocalWorkspace) -> None:
    local.paths.worktree.mkdir(parents=True)
    (local.paths.worktree / "stale").write_text("x")
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert not (worktree.path / "stale").exists()
        assert (worktree.path / "file.txt").is_file()


def test_registered_leftover_worktree_is_replaced(local: LocalWorkspace) -> None:
    with locked_worktree(local.workspace, pull_request(local.head)):
        pass
    git(local.paths.clone, "worktree", "prune", env=local.env)
    git(
        local.paths.clone,
        "worktree",
        "add",
        "--detach",
        str(local.paths.worktree),
        local.head,
        env=local.env,
    )
    (local.paths.worktree / "stale").write_text("x")
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert not (worktree.path / "stale").exists()


def new_ref(local: LocalWorkspace) -> None:
    git(local.paths.clone, "update-ref", "refs/heads/extra", local.head, env=local.env)


def changed_config(local: LocalWorkspace) -> None:
    git(local.paths.clone, "config", "core.x", "y", env=local.env)


def added_hook(local: LocalWorkspace) -> None:
    (local.paths.clone / "hooks" / "post-checkout").write_text("#!/bin/sh\n")


def added_info(local: LocalWorkspace) -> None:
    (local.paths.clone / "info" / "attributes").write_text("* filter=x\n")


def added_objects_info(local: LocalWorkspace) -> None:
    (local.paths.clone / "objects" / "info" / "alternates").write_text("/x\n")


@pytest.mark.parametrize(
    "change", [new_ref, changed_config, added_hook, added_info, added_objects_info]
)
def test_clone_change_deletes_the_clone(
    local: LocalWorkspace,
    change: Callable[[LocalWorkspace], None],
    caplog: pytest.LogCaptureFixture,
) -> None:
    with (
        caplog.at_level(logging.ERROR),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        (local.paths.clone / "info").mkdir(exist_ok=True)
        change(local)
    assert not local.paths.clone.exists()
    assert "changed during the run" in caplog.text
    assert_cleaned_up(local)


def test_commit_on_detached_head_keeps_the_clone(local: LocalWorkspace) -> None:
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        (local.paths.clone / "info").mkdir(exist_ok=True)
        commit_file(worktree.path, "new.txt", "new\n", local.env)
    assert local.paths.clone.exists()
    assert_cleaned_up(local)


def test_unreadable_snapshot_deletes_the_clone(local: LocalWorkspace) -> None:
    with locked_worktree(local.workspace, pull_request(local.head)):
        (local.paths.clone / "config").unlink()
        (local.paths.clone / "config").mkdir()
    assert not local.paths.clone.exists()
    assert_cleaned_up(local)


def test_marker_stays_when_deleting_the_clone_fails(
    local: LocalWorkspace, monkeypatch: pytest.MonkeyPatch
) -> None:
    real_remove = end_run_module.remove_tree

    def refuse_clone(path: Path) -> None:
        if path == local.paths.clone:
            raise WorkspaceError(f"cannot remove {path}")
        real_remove(path)

    monkeypatch.setattr(end_run_module, "remove_tree", refuse_clone)
    with (
        pytest.raises(WorkspaceError, match="cannot remove"),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        new_ref(local)
    assert local.paths.marker.exists()
    assert not local.paths.worktree.exists()
    assert lock_is_free(local)


def test_worker_deleting_its_worktree(local: LocalWorkspace) -> None:
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        shutil.rmtree(worktree.path)
        with pytest.raises(WorkspaceError):
            worktree.tree_id()
    assert_cleaned_up(local)


@pytest.mark.parametrize("error", [RuntimeError("block failed"), KeyboardInterrupt()])
def test_cleanup_when_the_block_raises(
    local: LocalWorkspace, error: BaseException
) -> None:
    with (
        pytest.raises(type(error)),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        raise error
    assert_cleaned_up(local)


def refuse_worktree_removal(
    local: LocalWorkspace, monkeypatch: pytest.MonkeyPatch
) -> None:
    real_remove = end_run_module.remove_tree

    def refuse(path: Path) -> None:
        if path == local.paths.worktree:
            raise WorkspaceError(f"cannot remove {path}")
        real_remove(path)

    monkeypatch.setattr(end_run_module, "remove_tree", refuse)


def test_removal_failure_while_raising_keeps_the_block_error(
    local: LocalWorkspace,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    refuse_worktree_removal(local, monkeypatch)
    with (
        caplog.at_level(logging.ERROR),
        pytest.raises(RuntimeError, match="block failed"),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        raise RuntimeError("block failed")
    assert "cannot remove" in caplog.text


def test_failed_worktree_removal_still_removes_marker_and_lock(
    local: LocalWorkspace, monkeypatch: pytest.MonkeyPatch
) -> None:
    refuse_worktree_removal(local, monkeypatch)
    with (
        pytest.raises(WorkspaceError, match="cannot remove"),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        pass
    assert not local.paths.marker.exists()
    assert lock_is_free(local)


class FailingWorktreeAdd(SubprocessCommandRunner):
    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
        run_as: OsUser | None = None,
    ) -> CommandResult:
        call = RecordedCall(list(argv), timeout, None)
        if argv[0] == "git" and git_subcommand(call) == "worktree" and "add" in argv:
            return CommandResult(128, "", "fatal: refused")
        return super().run(
            argv,
            timeout=timeout,
            env=env,
            cwd=cwd,
            stdin_text=stdin_text,
            run_as=run_as,
        )


def test_failure_before_the_yield_leaves_nothing(tmp_path: Path) -> None:
    for name in ("fetch", "head", "add"):
        (tmp_path / name).mkdir()
    fetch_failure = local_workspace(tmp_path / "fetch")
    shutil.rmtree(fetch_failure.origin)
    head_mismatch = local_workspace(tmp_path / "head")
    add_failure = local_workspace(tmp_path / "add", FailingWorktreeAdd())
    cases = [
        (fetch_failure, fetch_failure.head),
        (head_mismatch, "0" * 40),
        (add_failure, add_failure.head),
    ]
    for local, head in cases:
        with (
            pytest.raises(WorkspaceError),
            locked_worktree(local.workspace, pull_request(head)) as worktree,
        ):
            assert isinstance(worktree, Worktree)
            pytest.fail("the block must not run")
        assert_cleaned_up(local)


def test_a_job_starts_with_nothing_of_an_earlier_one_and_leaves_nothing(
    local: LocalWorkspace,
) -> None:
    leftover = local.paths.job.directory / "anything" / "left.txt"
    leftover.parent.mkdir(parents=True)
    leftover.write_text("left by a killed run", encoding="utf-8")

    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        assert not leftover.parent.exists()
        worktree.tree_id()
        assert local.paths.job.index.is_file()

    assert not local.paths.job.directory.exists()


def test_a_failed_job_leaves_no_job_directory(local: LocalWorkspace) -> None:
    with (
        pytest.raises(RuntimeError, match="the block failed"),
        locked_worktree(local.workspace, pull_request(local.head)),
    ):
        assert local.paths.job.directory.is_dir()
        raise RuntimeError("the block failed")

    assert not local.paths.job.directory.exists()
