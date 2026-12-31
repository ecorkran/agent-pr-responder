import json
import shutil
import sys
from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.host.credentials import EnvironmentCredentials
from agent_pr_responder.process import SubprocessCommandRunner
from agent_pr_responder.workspace import Worktree, build_isolated_env
from agent_pr_responder.workspace.admin_dir import read_admin_dir
from tests.support.git_repos import CloneAndWorktree, git, make_clone_and_worktree
from tests.support.recording_runner import RecordingRunner
from tests.support.round_setup import real_worktree
from tests.support.workspace_setup import parent_environment, write_global_config

RUNNER = SubprocessCommandRunner()


@pytest.fixture
def repos(tmp_path: Path) -> CloneAndWorktree:
    return make_clone_and_worktree(tmp_path)


@pytest.fixture
def worktree(repos: CloneAndWorktree, tmp_path: Path) -> Worktree:
    gh_dir = tmp_path / "isolation-gh"
    gh_dir.mkdir()
    env = build_isolated_env(
        {"PATH": "/usr/bin:/bin"}, gh_dir, tmp_path / "gitconfig", None
    )
    return Worktree(
        repos.worktree,
        repos.head,
        repos.clone,
        read_admin_dir(repos.worktree, repos.clone),
        tmp_path / "index",
        RUNNER,
        env,
        credentials=EnvironmentCredentials(
            parent_environment(write_global_config(tmp_path))
        ),
        run_as=None,
    )


def test_run_uses_worktree_environment_and_stdin(worktree: Worktree) -> None:
    code = (
        "import json, os, sys; print(os.getcwd()); "
        "print(json.dumps(sorted(os.environ))); "
        "print(sys.stdin.read())"
    )
    result = worktree.run([sys.executable, "-c", code], timeout=10, stdin_text="in é")
    cwd, names, stdin = result.stdout.splitlines()
    assert Path(cwd).resolve() == worktree.path.resolve()
    # The interpreter may add its own names on macOS; every given name is present.
    assert set(worktree.env) <= set(json.loads(names))
    assert "GH_TOKEN" not in names
    assert stdin == "in é"


def test_clean_tree_has_not_changed(worktree: Worktree) -> None:
    assert worktree.changed() is False


def test_modified_file_is_a_change(worktree: Worktree) -> None:
    (worktree.path / "file.txt").write_text("two\n")
    assert worktree.changed() is True


def test_untracked_file_is_a_change(worktree: Worktree) -> None:
    (worktree.path / "new.txt").write_text("new\n")
    assert worktree.changed() is True


def test_ignored_file_is_not_a_change(worktree: Worktree) -> None:
    (worktree.path / ".gitignore").write_text("ignored.txt\n")
    git(worktree.path, "add", ".gitignore", env=worktree.env)
    baseline = worktree.tree_id()
    (worktree.path / "ignored.txt").write_text("x\n")
    assert worktree.tree_id() == baseline


def test_read_change_shows_modified_and_untracked(worktree: Worktree) -> None:
    (worktree.path / "file.txt").write_text("two\n")
    (worktree.path / "new.txt").write_text("new\n")
    tree = worktree.tree_id()
    change = worktree.read_change(tree)
    assert "file.txt" in change.stat and "new.txt" in change.stat
    assert "+two" in change.diff and "+new" in change.diff
    assert change.tree == tree


def test_tracked_file_matched_by_gitignore_stays(worktree: Worktree) -> None:
    head_tree = worktree.tree_id()
    (worktree.path / ".gitignore").write_text("file.txt\n")
    tree = worktree.tree_id()
    assert worktree.changed_paths(head_tree, tree) == [".gitignore"]
    assert "deleted" not in worktree.read_change(tree).diff


def test_workers_git_diff_shows_the_edits_so_far(worktree: Worktree) -> None:
    (worktree.path / "file.txt").write_text("two\n")
    worktree.tree_id()
    result = worktree.run(["git", "diff"], timeout=10)
    assert "+two" in result.stdout


def test_change_not_utf8_is_a_workspace_error(worktree: Worktree) -> None:
    (worktree.path / "file.txt").write_bytes(b"caf\xe9\n")
    tree = worktree.tree_id()
    with pytest.raises(WorkspaceError, match="UTF-8"):
        worktree.read_change(tree)


def test_snapshot_commit(worktree: Worktree, repos: CloneAndWorktree) -> None:
    refs_before = git(repos.clone, "for-each-ref", env=repos.env)
    (worktree.path / "file.txt").write_text("two\n")
    commit = worktree.snapshot_commit()
    assert git(worktree.path, "rev-parse", "HEAD", env=repos.env).strip() == repos.head
    assert git(repos.clone, "for-each-ref", env=repos.env) == refs_before
    parent = git(worktree.path, "rev-parse", f"{commit}^", env=repos.env).strip()
    assert parent == repos.head
    shown = git(worktree.path, "show", f"{commit}:file.txt", env=repos.env)
    assert shown == "two\n"


def test_failing_git_call_carries_stderr(worktree: Worktree) -> None:
    shutil.rmtree(worktree.clone_path / "objects")
    with pytest.raises(WorkspaceError, match="exited"):
        worktree.changed()


def test_deleted_worktree_is_a_workspace_error(worktree: Worktree) -> None:
    shutil.rmtree(worktree.path)
    with pytest.raises(WorkspaceError, match="not a directory"):
        worktree.tree_id()


def test_the_models_sign_in_is_added_only_when_asked_for(tmp_path: Path) -> None:
    runner = RecordingRunner()
    worktree, _ = real_worktree(tmp_path, runner, {"MODEL_SIGN_IN": "secret"})
    isolated = dict(worktree.env)

    worktree.run(["true"], timeout=10, with_model_env=True)
    worktree.run(["true"], timeout=10)

    with_it, without_it = runner.calls
    assert with_it.env == {**isolated, "MODEL_SIGN_IN": "secret"}
    assert without_it.env == worktree.env == isolated
