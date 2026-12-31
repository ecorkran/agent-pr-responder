"""A real shared instance keeps two repositories apart (slice 110 design, D13).

The same checks as `test_two_repositories.py`, through everything a shared
instance adds: the app's credentials, two teams' files, and `gh` itself, which is
answered as GitHub would. Every value of a repository holds its mark.
"""

from __future__ import annotations

import json
import os
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

import pytest

from agent_pr_responder import shared_instance as shared_instance_module
from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.process import CommandResult, OsUser
from agent_pr_responder.target import RepositoryRef
from agent_pr_responder.worker import WorkerCallKind
from agent_pr_responder.workspace import Worktree
from tests.support.app_api import SLUG
from tests.support.fake_github import FakeGitHub, FakeRepository
from tests.support.gh import result
from tests.support.git_repos import git, git_env, make_origin
from tests.support.recording_runner import git_subcommand
from tests.support.replaying_runner import RecordedCall
from tests.support.shared_stage import (
    BOT,
    MODEL_KEY,
    SharedHome,
    SharedRunner,
    shared_home,
)
from tests.support.shared_text import MODEL_VARIABLE
from tests.support.workspace_setup import PULL_BRANCH
from tests.test_two_repositories import FIRST, NETWORK, SECOND, MarkedWorker

TOKEN = "GH_TOKEN"


@dataclass
class GitHubRunner(SharedRunner):
    """Answers `gh` from the fake once the instance has started."""

    github: FakeGitHub | None = None
    # Brings the fake's branches level with what was pushed.
    before_gh: Callable[[], None] | None = None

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
        if argv[0] != "gh" or self.github is None:
            return super().run(
                argv,
                timeout=timeout,
                env=env,
                cwd=cwd,
                stdin_text=stdin_text,
                run_as=run_as,
            )
        assert env is not None
        self.calls.append(RecordedCall(list(argv), timeout, dict(env)))
        if self.before_gh is not None:
            self.before_gh()
        return result(self.github.answer(argv, env[TOKEN]))

    def answer_child(self, call: RecordedCall) -> CommandResult:
        """Run what stands for the setup, the checks and the worker."""
        if call.argv[0] == "true":
            return result("")
        return super().answer_child(call)


@dataclass
class Workers:
    """Gives each prompt to the worker of the repository it is about."""

    by_mark: dict[str, MarkedWorker] = field(
        default_factory=lambda: {m: MarkedWorker(m) for m in (FIRST, SECOND)}
    )

    def call(
        self,
        prompt: str,
        worktree: Worktree,
        config: WorkerConfig,
        kind: WorkerCallKind,
    ) -> str:
        mark = FIRST if FIRST in prompt else SECOND
        return self.by_mark[mark].call(prompt, worktree, config, kind)


def team_file(mark: str) -> str:
    return (
        f'reviewers = ["reviewer-{mark}[bot]"]\nround_limit = 3\n'
        f'setup = ["true", "setup-{mark}"]\nchecks = [["true", "check-{mark}"]]\n'
        f'[defaults]\nrespond = "fix"\ninstructions = "wishes of {mark}"\n'
    )


@dataclass
class Played:
    """The instance after two polls, with a review on each before every poll."""

    home: SharedHome
    repositories: dict[str, FakeRepository]
    workers: Workers
    lines: list[str]


@pytest.fixture(scope="module")
def played(tmp_path_factory: pytest.TempPathFactory) -> Played:
    """Played once: each round makes some fifty git calls, and no test changes it."""
    with pytest.MonkeyPatch.context() as monkeypatch:
        return play(tmp_path_factory.mktemp("shared"), monkeypatch)


def play(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Played:
    monkeypatch.setenv(TOKEN, "a-persons-own-token")
    home = shared_home(tmp_path, monkeypatch)
    env = git_env(tmp_path)
    origins: dict[str, Path] = {}
    repositories: dict[str, FakeRepository] = {}
    for mark in (FIRST, SECOND):
        (tmp_path / mark).mkdir()
        origin, head = make_origin(tmp_path / mark, env)
        git(origin, "branch", PULL_BRANCH, head, env=env)
        origins[mark] = origin
        repositories[mark] = FakeRepository(
            f"owner-{mark}",
            mark,
            f"author-{mark}",
            team_file(mark),
            PULL_BRANCH,
            head,
            head,
        )

    def local_url(ref: RepositoryRef) -> str:
        return str(origins[ref.repository])

    def read_branches() -> None:
        for mark, repository in repositories.items():
            shown = git(origins[mark], "rev-parse", PULL_BRANCH, env=env)
            repository.branch_head = shown.strip()

    monkeypatch.setattr(shared_instance_module, "clone_url", local_url)
    home.configure({f"github.com/owner-{m}/{m}": 9 for m in (FIRST, SECOND)})
    runner = GitHubRunner()
    home.runner = runner
    runner.before_gh = read_branches
    instance = home.start()
    runner.github = FakeGitHub(SLUG, list(repositories.values()))
    runner.calls.clear()
    workers, lines = Workers(), list[str]()
    watcher = instance.watcher(workers, lines.append, dry_run=False)
    for number in (1, 2):
        for mark, repository in repositories.items():
            repository.add_review(number, f"reviewer-{mark}", f"finding of {mark}")
        assert not watcher.poll().failed
        read_branches()
        for mark, repository in repositories.items():
            repository.head = repository.branch_head
            head_ref = "refs/pull/1/head"
            git(origins[mark], "update-ref", head_ref, repository.head, env=env)
    return Played(home, repositories, workers, lines)


def as_text(call: RecordedCall) -> str:
    """Everything a command was given."""
    return json.dumps([call.argv, call.env, str(call.cwd), call.stdin_text])


def test_no_command_is_about_both_repositories(played: Played) -> None:
    calls = played.home.runner.calls
    assert not [c.argv for c in calls if FIRST in as_text(c) and SECOND in as_text(c)]
    for mark in (FIRST, SECOND):
        assert any(mark in as_text(call) for call in calls)


def test_each_token_reaches_only_its_repositorys_calls(played: Played) -> None:
    signed_in = [c for c in played.home.runner.calls if c.env and TOKEN in c.env]
    git_calls = [call for call in signed_in if call.argv[0] == "git"]
    assert {git_subcommand(call) for call in git_calls} == NETWORK
    # The rest are `gh`, which the fake refuses with another repository's token.
    assert {call.argv[0] for call in signed_in} == {"gh", "git"}
    assert "a-persons-own-token" not in "".join(map(as_text, played.home.runner.calls))
    for call in git_calls:
        assert call.env is not None
        (mark,) = [m for m in (FIRST, SECOND) if m in as_text(call)]
        assert call.env[TOKEN].startswith(f"ghs_{mark}-write-")


def test_no_command_line_holds_a_secret(played: Played) -> None:
    shown = json.dumps([call.argv for call in played.home.runner.calls])
    shown += "\n".join(played.lines)
    for secret in (*played.home.api.given, MODEL_KEY):
        assert secret not in shown
    assert played.home.api.given


def test_the_models_sign_in_is_given_only_to_the_worker(played: Played) -> None:
    with_model = [
        call
        for call in played.home.runner.calls
        if call.env and MODEL_VARIABLE in call.env
    ]
    assert [call.argv[-1] for call in with_model] == [
        f"worker-{mark}" for mark in (FIRST, SECOND, FIRST, SECOND)
    ]
    homes = {str(call.env and call.env["HOME"]) for call in with_model}
    assert len(homes) == 2 and str(os.environ.get("HOME")) not in homes


def test_what_was_written_and_asked_holds_nothing_of_the_other(played: Played) -> None:
    for mark, other in ((FIRST, SECOND), (SECOND, FIRST)):
        repository = played.repositories[mark]
        worker = played.workers.by_mark[mark]
        assert len(worker.prompts) == 2
        assert all(f"wishes of {mark}" in prompt for prompt in worker.prompts)
        assert other not in "".join(worker.prompts)
        assert repository.written and other not in repr(repository.written)
        (record,) = repository.comments
        assert record["author"] == {"__typename": "Bot", "login": SLUG}
        assert all(thread["isResolved"] for thread in repository.threads)


def test_the_commits_are_the_apps(played: Played) -> None:
    for mark, repository in played.repositories.items():
        origin = played.home.home / mark / "origin"
        shown = git(origin, "log", "--format=%an|%ae", f"main..{repository.head}")
        address = f"42+{BOT}@users.noreply.github.com"
        assert shown.splitlines() == [f"{BOT}|{address}"] * 2
