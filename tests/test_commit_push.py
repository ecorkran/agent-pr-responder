"""The commit identity, the commit and the push (design D5)."""

from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest

from review_agent.errors import (
    CommandTimedOutError,
    PushFailedError,
    WorkspaceError,
)
from review_agent.process import CommandResult
from review_agent.workspace import CommitIdentity
from review_agent.workspace.repository_env import (
    GIT_COMMON_DIR_VARIABLE,
    GIT_DIR_VARIABLE,
)
from tests.support.git_repos import git
from tests.support.recording_runner import RecordingRunner, git_subcommand
from tests.support.workspace_setup import (
    OPERATOR_EMAIL,
    OPERATOR_NAME,
    LocalWorkspace,
    local_workspace,
    locked_worktree,
    pull_request,
)

BRANCH = "branch"
IDENTITY = CommitIdentity("A Person", "person@example.invalid")
PARENT_ENV_SUBCOMMANDS = {"clone", "fetch", "push", "config"}
NO_REPOSITORY_SUBCOMMANDS = {"clone", "--version", "config"}


class PushTimesOut(RecordingRunner):
    """Runs everything but `git push`, which times out."""

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
    ) -> CommandResult:
        if "push" in argv:
            raise CommandTimedOutError("push took too long")
        return super().run(
            argv, timeout=timeout, env=env, cwd=cwd, stdin_text=stdin_text
        )


def with_branch(local: LocalWorkspace) -> LocalWorkspace:
    """Give the origin the pull request's branch, at the head."""
    git(local.origin, "branch", BRANCH, local.head, env=local.env)
    return local


def refs(repository: Path, env: dict[str, str]) -> str:
    return git(repository, "for-each-ref", env=env)


def branch_head(local: LocalWorkspace) -> str:
    return git(local.origin, "rev-parse", f"refs/heads/{BRANCH}", env=local.env).strip()


def test_identity_comes_from_the_global_configuration(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with local.workspace.run_lock():
        identity = local.workspace.read_commit_identity()
    assert identity == CommitIdentity(OPERATOR_NAME, OPERATOR_EMAIL)


def test_identity_follows_an_include(tmp_path: Path) -> None:
    local = local_workspace(tmp_path, identity_set=False)
    included = tmp_path / "included.gitconfig"
    included.write_text("[user]\n\tname = In\n\temail = in@x.invalid\n", "utf-8")
    local.global_config.write_text(f"[include]\n\tpath = {included}\n", "utf-8")
    with local.workspace.run_lock():
        identity = local.workspace.read_commit_identity()
    assert identity == CommitIdentity("In", "in@x.invalid")


@pytest.mark.parametrize(
    ("configuration", "key"),
    [
        ("", "user.name"),
        ("[user]\n\tname = Only Name\n", "user.email"),
        ("[user]\n\tname = Only Name\n\temail =\n", "user.email"),
    ],
)
def test_missing_identity_value_is_named(
    tmp_path: Path, configuration: str, key: str
) -> None:
    local = local_workspace(tmp_path)
    local.global_config.write_text(configuration, "utf-8")
    with local.workspace.run_lock(), pytest.raises(WorkspaceError, match=key):
        local.workspace.read_commit_identity()


def test_unreadable_configuration_carries_git_stderr(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    local.global_config.write_text("[broken\n", "utf-8")
    with (
        local.workspace.run_lock(),
        pytest.raises(WorkspaceError, match="bad config"),
    ):
        local.workspace.read_commit_identity()


def test_commit_holds_the_tree_on_the_head_and_moves_nothing(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        (worktree.path / "file.txt").write_text("two\n", encoding="utf-8")
        tree = worktree.tree_id()
        before = refs(local.paths.clone, local.env)
        commit = worktree.commit_change(tree, "Subject\n\nBody", IDENTITY)
        shown = git(
            local.paths.clone,
            "show",
            "-s",
            "--format=%P|%T|%an|%ae|%cn|%ce|%B",
            commit,
            env=local.env,
        )
        assert shown.rstrip("\n").split("|") == [
            local.head,
            tree,
            IDENTITY.name,
            IDENTITY.email,
            IDENTITY.name,
            IDENTITY.email,
            "Subject\n\nBody",
        ]
        head = git(worktree.path, "rev-parse", "HEAD", env=local.env).strip()
        assert head == local.head
        assert refs(local.paths.clone, local.env) == before


def test_snapshot_commit_is_on_the_head(tmp_path: Path) -> None:
    local = local_workspace(tmp_path)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        commit = worktree.snapshot_commit()
        shown = git(
            local.paths.clone, "show", "-s", "--format=%P|%an", commit, env=local.env
        )
        assert shown.strip() == f"{local.head}|review-agent"


def test_push_moves_the_origin_branch_and_adds_no_ref(tmp_path: Path) -> None:
    local = with_branch(local_workspace(tmp_path))
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        (worktree.path / "file.txt").write_text("two\n", encoding="utf-8")
        commit = worktree.commit_change(worktree.tree_id(), "Change", IDENTITY)
        before = refs(local.paths.clone, local.env)
        worktree.push(commit, BRANCH)
        assert branch_head(local) == commit
        assert refs(local.paths.clone, local.env) == before


def test_push_to_a_moved_branch_is_rejected(tmp_path: Path) -> None:
    local = with_branch(local_workspace(tmp_path))
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        commit = worktree.commit_change(worktree.tree_id(), "Mine", IDENTITY)
        theirs = git(
            local.origin,
            "commit-tree",
            f"{local.head}^{{tree}}",
            "-p",
            local.head,
            "-m",
            "Theirs",
            env=local.env,
        ).strip()
        git(local.origin, "update-ref", f"refs/heads/{BRANCH}", theirs, env=local.env)
        with pytest.raises(PushFailedError, match="rejected"):
            worktree.push(commit, BRANCH)
        assert branch_head(local) == theirs


def test_push_that_cannot_run_is_a_failed_push(tmp_path: Path) -> None:
    local = with_branch(local_workspace(tmp_path, PushTimesOut()))
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        commit = worktree.commit_change(worktree.tree_id(), "Change", IDENTITY)
        with pytest.raises(PushFailedError, match="push took too long"):
            worktree.push(commit, BRANCH)


def test_every_git_call_names_its_repository(tmp_path: Path) -> None:
    runner = RecordingRunner()
    local = with_branch(local_workspace(tmp_path, runner))
    with local.workspace.run_lock() as lock:
        identity = local.workspace.read_commit_identity()
        request = pull_request(local.head)
        with local.workspace.open_worktree(request, lock) as worktree:
            (worktree.path / "file.txt").write_text("two\n", encoding="utf-8")
            tree = worktree.tree_id()
            worktree.read_change(tree)
            commit = worktree.commit_change(tree, "Change", identity)
            worktree.push(commit, BRANCH)
    calls = runner.git_calls()
    assert {git_subcommand(call) for call in calls} >= (
        PARENT_ENV_SUBCOMMANDS | NO_REPOSITORY_SUBCOMMANDS
    )
    for call in calls:
        subcommand = git_subcommand(call)
        assert call.env is not None
        if subcommand == "config":
            assert "--global" in call.argv
        if subcommand not in NO_REPOSITORY_SUBCOMMANDS:
            assert GIT_DIR_VARIABLE in call.env, call.argv
            assert GIT_COMMON_DIR_VARIABLE in call.env, call.argv
        # Only the parent's environment names the test's global configuration.
        has_parent = call.env["GIT_CONFIG_GLOBAL"] == str(local.global_config)
        assert has_parent == (subcommand in PARENT_ENV_SUBCOMMANDS), call.argv
