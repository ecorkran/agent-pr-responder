"""A command in the worktree runs as the worker user; the operator's git does not."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from agent_pr_responder.process import OsUser
from tests.container.support import container_workspace, switching_runner
from tests.support.workspace_setup import locked_worktree, pull_request

REPORT_IDENTITY = (
    "import json, os; "
    "print(json.dumps({'uid': os.getuid(), 'gid': os.getgid(), "
    "'groups': os.getgroups(), 'home': os.environ['HOME']}))"
)


def test_a_command_runs_as_the_worker_user(
    worker_user: OsUser, state_parent: Path
) -> None:
    local = container_workspace(state_parent, worker_user)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        result = worktree.run([sys.executable, "-I", "-c", REPORT_IDENTITY], timeout=30)
    assert result.returncode == 0, result.stderr
    identity = json.loads(result.stdout)
    assert identity == {
        "uid": worker_user.uid,
        "gid": worker_user.gid,
        "groups": [],
        "home": str(worker_user.home),
    }


def test_agent_pr_responders_own_git_calls_run_as_root(
    worker_user: OsUser, state_parent: Path
) -> None:
    runner = switching_runner()
    local = container_workspace(state_parent, worker_user, runner)
    with locked_worktree(local.workspace, pull_request(local.head)) as worktree:
        worktree.run(["git", "status"], timeout=30)
        (worktree.path / "new.txt").write_text("new\n", encoding="utf-8")
        worktree.read_change(worktree.tree_id())
    as_worker = [call for call in runner.git_calls() if call.run_as is not None]
    # Only the one command the test sent ran as the worker; the rest is root's.
    assert [call.argv for call in as_worker] == [["git", "status"]]
    assert len(runner.git_calls()) > len(as_worker)
