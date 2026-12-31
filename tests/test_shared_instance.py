"""Starting a shared instance, and what it gives (slice 110 design, D5 and D10)."""

from __future__ import annotations

import os
from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder import instance as instance_module
from agent_pr_responder import shared_instance as shared_instance_module
from agent_pr_responder.errors import (
    AgentPrResponderError,
    ConfigError,
    HostError,
    IsolationError,
)
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.instance import Instance, open_instance
from agent_pr_responder.process import CommandResult, OsUser
from agent_pr_responder.process.redacting_runner import REMOVED_SECRET
from agent_pr_responder.shared_instance import SharedInstance
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.worker_user import WORKER_USER_VARIABLE
from agent_pr_responder.worker_user.constants import (
    END_PROCESSES_MODULE,
    REMOVE_OPEN_FILES_MODULE,
)
from agent_pr_responder.workspace import CommitIdentity
from tests.support.app_api import http_error
from tests.support.app_keys import write_key
from tests.support.config_text import section
from tests.support.git_repos import git_env, make_origin
from tests.support.replaying_runner import RecordedCall
from tests.support.shared_stage import (
    BOT,
    SharedHome,
    current_user,
    shared_home,
)
from tests.support.shared_text import MODEL_VARIABLE
from tests.support.workspace_setup import REF, locked_worktree, pull_request

FIX, LIST = TokenPurpose.FIX, TokenPurpose.LIST


@pytest.fixture
def home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> SharedHome:
    return shared_home(tmp_path, monkeypatch)


def refused(home: SharedHome, error: type[AgentPrResponderError]) -> str:
    """Start, be refused before any host call, and return why."""
    with pytest.raises(error) as caught:
        home.start()
    assert home.runner.gh_calls() == [] and home.api.requests == []
    return str(caught.value)


def test_it_needs_a_worker_user_before_the_file_is_read(home: SharedHome) -> None:
    home.config.write_text("not toml [", encoding="utf-8")
    with pytest.raises(IsolationError, match=WORKER_USER_VARIABLE):
        SharedInstance(home.runner, None, home.now, home.api.open)
    assert home.runner.calls == []


def test_the_key_must_be_hidden_and_is_not_read_before_that(home: SharedHome) -> None:
    home.key_file.write_text("no key", encoding="utf-8")
    home.runner.reachable = {str(home.key_file)}
    assert f"read {home.key_file}, which holds a sign-in" in refused(
        home, IsolationError
    )


def test_every_refusal_comes_before_the_host(home: SharedHome) -> None:
    write_key(home.key_file, mode=0o644)
    assert "open to other users" in refused(home, ConfigError)

    write_key(home.key_file, b"no key")
    assert "is not an RSA private key" in refused(home, ConfigError)

    home.config.write_text("[shared]\n", encoding="utf-8")
    assert "shared.default_model" in refused(home, ConfigError)


@pytest.mark.parametrize("value", [None, "", "short"])
def test_a_variable_of_the_model_must_hold_a_secret(
    home: SharedHome, monkeypatch: pytest.MonkeyPatch, value: str | None
) -> None:
    if value is None:
        monkeypatch.delenv(MODEL_VARIABLE)
    else:
        monkeypatch.setenv(MODEL_VARIABLE, value)
    message = refused(home, ConfigError)
    assert MODEL_VARIABLE in message
    assert not value or value not in message


def test_a_wrong_slug_is_refused(home: SharedHome) -> None:
    home.runner.viewer = "another[bot]"
    with pytest.raises(ConfigError, match="knows the app as 'another\\[bot\\]'"):
        home.start()


def test_an_app_taken_off_one_repository_serves_the_others(home: SharedHome) -> None:
    home.configure({"github.com/owner/a": 1, "github.com/owner/b": 1})
    home.api.installation_errors = {"a": http_error(404)}
    home.start()

    home.api.installation = http_error(404)
    with pytest.raises(HostError, match="owner/a failed.*is not installed there"):
        home.start()


def test_repositories_and_purposes_have_their_own_credentials(home: SharedHome) -> None:
    home.configure({"github.com/owner/name": 1, "github.com/owner/other": 1})
    shared = home.start()
    other = replace(REF, repository="other")
    accesses = [shared.access(ref, p) for ref in (REF, other) for p in (FIX, LIST)]
    assert len({id(access.host) for access in accesses}) == 4

    home.runner.calls.clear()
    for access in accesses * 2:
        access.host.identify_operator(REF.host)

    tokens = [call.env["GH_TOKEN"] for call in home.runner.gh_calls() if call.env]
    assert len(set(tokens[:4])) == 4 and tokens[:4] == tokens[4:]
    names = [token.removeprefix("ghs_").rpartition("-")[0] for token in tokens[:4]]
    assert names == ["name-write", "name-read", "other-write", "other-read"]
    # The same objects for the same question, in any letter case.
    assert shared.access(replace(REF, owner="OWNER"), FIX) is accesses[0]


def test_the_models_sign_in_is_kept_from_the_hosts_calls(home: SharedHome) -> None:
    shared = home.start()
    shared.access(REF, FIX).host.identify_operator(REF.host)
    assert all(
        call.env and MODEL_VARIABLE not in call.env for call in home.runner.gh_calls()
    )


def test_a_change_that_needs_a_restart_fails_the_question(home: SharedHome) -> None:
    shared = home.start()
    text = home.config.read_text(encoding="utf-8")
    shared.settings.for_repository(REF)
    for old, new in (
        ('client_id = "Iv0.example"', 'client_id = "another"'),
        (f'"{MODEL_VARIABLE}"', f'"{MODEL_VARIABLE}", "ANOTHER"'),
    ):
        home.config.write_text(text.replace(old, new), encoding="utf-8")
        with pytest.raises(ConfigError, match="restart it"):
            shared.settings.for_repository(REF)

    # Anything else applies at once.
    home.config.write_text(text.replace("daily_jobs = 20", "daily_jobs = 3"))
    limits = shared.load_config().shared_instance()[1].repositories
    assert [limit.daily_jobs for limit in limits.values()] == [3]


def test_a_job_commits_as_the_app_and_shows_no_secret(
    home: SharedHome, monkeypatch: pytest.MonkeyPatch
) -> None:
    origin, head = make_origin(home.home, git_env(home.home))

    def local_url(ref: PullRequestRef) -> str:
        return str(origin)

    def answer(call: RecordedCall) -> CommandResult:
        """Run what a round would run; the other children are answered."""
        if call.argv[0] != "sh":
            return home.runner.answer_child(call)
        return home.runner.inner.run(
            call.argv, timeout=call.timeout, env=call.env, cwd=call.cwd
        )

    monkeypatch.setattr(shared_instance_module, "clone_url", local_url)
    home.runner.as_user = answer
    workspace = home.start().access(REF, FIX).workspace
    identity = workspace.read_commit_identity()
    assert identity == CommitIdentity(BOT, f"42+{BOT}@users.noreply.github.com")

    key_line = home.key_file.read_text(encoding="utf-8").splitlines()[1]
    shown = ["sh", "-c", f'echo "${MODEL_VARIABLE} {key_line}"; echo $HOME']
    with locked_worktree(workspace, pull_request(head)) as worktree:
        plain = worktree.run(shown, timeout=10)
        with_model = worktree.run(shown, timeout=10, with_model_env=True)
        commit = worktree.commit_change(worktree.tree_id(), "message", identity)
        author = ["sh", "-c", f"git log -1 --format=%ae {commit}"]
        assert worktree.run(author, timeout=10).stdout.strip() == identity.email

    first, job_home = plain.stdout.splitlines()
    assert first == f" {REMOVED_SECRET}" and job_home.endswith("/owner/name/1/home")
    assert with_model.stdout.splitlines()[0] == f"{REMOVED_SECRET} {REMOVED_SECRET}"


def test_what_killed_jobs_left_is_cleared(home: SharedHome) -> None:
    left = home.state / "jobs" / "github.com" / "o" / "n" / "7" / "home" / "file"
    left.parent.mkdir(parents=True)
    left.write_text("left\n", encoding="utf-8")
    shared = home.start()
    assert left.exists()
    home.runner.calls.clear()

    shared.clear_jobs()

    assert list((home.state / "jobs").iterdir()) == []
    # The worker's processes were ended first, and then its files removed.
    children = [(call.argv[3], call.run_as) for call in home.runner.calls]
    assert children == [
        (END_PROCESSES_MODULE, current_user()),
        (REMOVE_OPEN_FILES_MODULE, current_user()),
    ]


def test_the_file_decides_which_kind_is_opened(
    home: SharedHome, monkeypatch: pytest.MonkeyPatch
) -> None:
    def find_worker(name: str) -> OsUser:
        return current_user()

    monkeypatch.setattr(os, "geteuid", lambda: 0)
    monkeypatch.setenv(WORKER_USER_VARIABLE, "worker")
    monkeypatch.setattr(instance_module, "find_os_user", find_worker)
    monkeypatch.setattr(instance_module, "open_without_redirect", home.api.open)
    assert isinstance(open_instance(home.runner, home.now), SharedInstance)


@pytest.mark.parametrize(
    "text", [section("github.com/a/b", '["x"]'), "not toml [", None]
)
def test_any_other_file_is_one_persons_and_nothing_is_said(
    home: SharedHome, text: str | None, caplog: pytest.LogCaptureFixture
) -> None:
    home.config.unlink()
    if text is not None:
        home.config.write_text(text, encoding="utf-8")
    assert isinstance(open_instance(home.runner, home.now), Instance)
    assert home.runner.calls == [] and not caplog.records


def test_a_shared_file_with_no_worker_user_is_refused(
    home: SharedHome, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(os, "geteuid", lambda: 1000)
    monkeypatch.delenv(WORKER_USER_VARIABLE, raising=False)
    with pytest.raises(IsolationError, match="runs other people's code"):
        open_instance(home.runner, home.now)
    assert home.runner.calls == []
