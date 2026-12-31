import json
from pathlib import Path

import pytest

from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.errors import (
    AgentPrResponderError,
    CommandDirectoryError,
    CommandOutputError,
    CommandStartError,
    CommandTimedOutError,
    WorkerError,
)
from agent_pr_responder.host.credentials import EnvironmentCredentials
from agent_pr_responder.process import CommandResult
from agent_pr_responder.worker import WorkerCallKind
from agent_pr_responder.worker.process_worker import ProcessWorker, child_argv
from agent_pr_responder.workspace import Worktree, build_isolated_env
from tests.support.replaying_runner import ExpectedCall, ReplayingCommandRunner

CONFIG = WorkerConfig(profile="sdk", model="model-x", timeout_seconds=123)
MODEL_ENV = {"MODEL_SIGN_IN": "for the worker"}
RESPONSE = json.dumps({"final_message": "the answer"})


def worktree_for(
    tmp_path: Path, call: ExpectedCall
) -> tuple[Worktree, ReplayingCommandRunner]:
    runner = ReplayingCommandRunner([call])
    env = build_isolated_env(
        {"PATH": "/bin", "GH_TOKEN": "secret"},
        tmp_path / "gh",
        tmp_path / "gitconfig",
        None,
    )
    clone = tmp_path / "clone"
    worktree = Worktree(
        tmp_path / "wt",
        "abc",
        clone,
        clone / "worktrees" / "wt",
        tmp_path / "index",
        runner,
        env,
        credentials=EnvironmentCredentials(env),
        run_as=None,
        model_env=MODEL_ENV,
    )
    return worktree, runner


def test_call_passes_request_and_returns_final_message(tmp_path: Path) -> None:
    worktree, runner = worktree_for(
        tmp_path, ExpectedCall(child_argv(), CommandResult(0, RESPONSE, ""))
    )
    assert (
        ProcessWorker().call("the prompt", worktree, CONFIG, WorkerCallKind.FIX)
        == "the answer"
    )
    (call,) = runner.calls
    assert call.timeout == 123
    assert call.stdin_text is not None
    assert json.loads(call.stdin_text) == {
        "kind": "fix",
        "profile": "sdk",
        "model": "model-x",
        "prompt": "the prompt",
    }
    assert call.cwd == tmp_path / "wt"
    isolated = build_isolated_env(
        {"PATH": "/bin"}, tmp_path / "gh", tmp_path / "gitconfig", None
    )
    assert call.env == {**isolated, **MODEL_ENV}


@pytest.mark.parametrize(
    ("result", "message"),
    [
        (CommandResult(1, "", "Traceback\nboom at the end"), "exited 1"),
        (CommandResult(0, '{"other": 1}', "stderr end"), "not valid"),
        (CommandResult(0, "", "stderr end"), "not valid"),
    ],
    ids=["non-zero exit", "bad response", "empty stdout"],
)
def test_failures_carry_the_end_of_stderr(
    tmp_path: Path, result: CommandResult, message: str
) -> None:
    worktree, _ = worktree_for(tmp_path, ExpectedCall(child_argv(), result))
    with pytest.raises(WorkerError, match=message) as raised:
        ProcessWorker().call("p", worktree, CONFIG, WorkerCallKind.FIX)
    assert result.stderr.splitlines()[-1] in str(raised.value)


@pytest.mark.parametrize(
    "error",
    [
        CommandStartError("cannot start"),
        CommandTimedOutError("timed out"),
        CommandOutputError("not UTF-8"),
        CommandDirectoryError("not a directory"),
    ],
)
def test_runner_errors_become_worker_errors(
    tmp_path: Path, error: AgentPrResponderError
) -> None:
    worktree, _ = worktree_for(tmp_path, ExpectedCall(child_argv(), error=error))  # type: ignore[arg-type]
    with pytest.raises(WorkerError) as raised:
        ProcessWorker().call("p", worktree, CONFIG, WorkerCallKind.FIX)
    assert raised.value.__cause__ is error
