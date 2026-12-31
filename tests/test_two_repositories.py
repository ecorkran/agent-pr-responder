"""One instance serving two repositories keeps them apart (slice 110 design, D13).

The two differ in everything a shared instance has per repository: who opened the
pull request, the settings, the token, the commit identity and the model's sign-in.
Every value of a repository holds that repository's mark, so anything of one that
turns up in a round of the other is found by its mark.
"""

from __future__ import annotations

import json
import re
from collections.abc import Sequence
from dataclasses import dataclass, field, replace
from pathlib import Path

import pytest

from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.host.credentials import EnvironmentCredentials
from agent_pr_responder.host.port import Operator, SubmittedReview
from agent_pr_responder.round import run_round
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.worker import WorkerCallKind
from agent_pr_responder.workspace import CommitIdentity, Workspace, Worktree
from agent_pr_responder.workspace.workspace_paths import WorkspacePaths, jobs_dir
from tests.support.config_text import repository_config
from tests.support.fixed_settings import FixedSettings
from tests.support.git_repos import git, git_env, make_origin
from tests.support.recording_host import RecordingHost
from tests.support.recording_runner import RecordingRunner, git_subcommand
from tests.support.replaying_runner import RecordedCall
from tests.support.round_helpers import NOW, fixed_clock, open_thread
from tests.support.scripted_worker import answer_message
from tests.support.workspace_setup import (
    PULL_BRANCH,
    parent_environment,
    pull_request,
    write_global_config,
)

AGENT = "the-agent"
FIRST, SECOND = "mark-first", "mark-second"
# Not names a person can have exported: their real values would be in the calls.
TOKEN, MODEL_SIGN_IN = "TEST_HOST_TOKEN", "TEST_MODEL_SIGN_IN"
NETWORK = {"clone", "fetch", "push"}
TIMEOUT_SECONDS = 10


@dataclass
class MarkedWorker:
    """Runs one command with the model's sign-in, edits, and fixes every finding."""

    mark: str
    prompts: list[str] = field(default_factory=list[str])

    def call(
        self,
        prompt: str,
        worktree: Worktree,
        config: WorkerConfig,
        kind: WorkerCallKind,
    ) -> str:
        self.prompts.append(prompt)
        worktree.run(
            ["true", f"worker-{self.mark}"],
            timeout=TIMEOUT_SECONDS,
            with_model_env=True,
        )
        with (worktree.path / "file.txt").open("a", encoding="utf-8") as file:
            file.write(f"edit {len(self.prompts)} of {self.mark}\n")
        (thread_id,) = re.findall(r"^Thread id: (\S+)$", prompt, re.MULTILINE)
        return answer_message(**{thread_id: ("fixed", f"reply of {self.mark}")})


@dataclass
class Repository:
    """One repository as the instance holds it, and its side of the host."""

    mark: str
    ref: PullRequestRef
    origin: Path
    host: RecordingHost
    workspace: Workspace
    worker: MarkedWorker
    env: dict[str, str]

    def new_review(self, number: int) -> None:
        """A review with one open finding, later than the ones before it."""
        login = f"reviewer-{self.mark}"
        thread_id = f"T{number}-{self.mark}"
        self.host.threads.append(
            open_thread(thread_id, login, f"finding {number} of {self.mark}")
        )
        self.host.reviews.append(
            SubmittedReview(
                f"PRR_{number}-{self.mark}", login, NOW.replace(hour=number)
            )
        )

    def pushed_head(self) -> str:
        """The branch's head, made the pull request's as the host would."""
        head = git(self.origin, "rev-parse", PULL_BRANCH, env=self.env).strip()
        name = f"refs/pull/{self.ref.number}/head"
        git(self.origin, "update-ref", name, head, env=self.env)
        self.host.pull_request = replace(self.host.pull_request, head_sha=head)
        return head


@dataclass
class TwoRepositories:
    """One state directory, one command runner and two repositories."""

    state: Path
    runner: RecordingRunner
    settings: FixedSettings
    by_mark: dict[str, Repository]

    def round_of(self, mark: str, number: int) -> list[RecordedCall]:
        """Run a round on one repository; return the commands it started."""
        repository = self.by_mark[mark]
        repository.new_review(number)
        before = len(self.runner.calls)
        run = run_round(
            repository.host.pull_request.url,
            self.settings,
            repository.host,
            repository.workspace,
            repository.worker,
            fixed_clock,
            dry_run=False,
            unattended=True,
        )
        assert run.failure is None
        return self.runner.calls[before:]


def make_repository(
    tmp_path: Path, state: Path, runner: RecordingRunner, mark: str, token: str
) -> Repository:
    """A repository whose every value holds `mark`."""
    home = tmp_path / mark
    home.mkdir()
    env = git_env(home)
    origin, head = make_origin(home, env)
    git(origin, "branch", PULL_BRANCH, head, env=env)
    ref = PullRequestRef("github.com", f"owner-{mark}", mark, 1)
    # The parent's environment is the instance's, so it holds no mark.
    parent_env = parent_environment(write_global_config(tmp_path))
    request = replace(pull_request(head, ref), author_login=f"author-{mark}")
    return Repository(
        mark,
        ref,
        origin,
        RecordingHost(Operator(ref.host, AGENT), request, origin=origin, git_env=env),
        Workspace(
            runner,
            state,
            lambda _: str(origin),
            parent_env,
            None,
            credentials=EnvironmentCredentials({**parent_env, TOKEN: token}),
            commit_identity=CommitIdentity(f"bot {mark}", f"{mark}@example.invalid"),
            model_env={MODEL_SIGN_IN: f"model of {mark}"},
        ),
        MarkedWorker(mark),
        env,
    )


def two_repositories(tmp_path: Path, tokens: dict[str, str]) -> TwoRepositories:
    """The instance under test; `tokens` is what each repository signs in with."""
    state, runner = tmp_path / "state", RecordingRunner()
    sections = {
        mark: repository_config([f"reviewer-{mark}"]).model_copy(
            update={
                "round_limit": 3,
                "setup": ["true", f"setup-{mark}"],
                "own_review": ["true", f"review-{mark}"],
                "checks": [["true", f"check-{mark}"]],
            }
        )
        for mark in (FIRST, SECOND)
    }
    return TwoRepositories(
        state,
        runner,
        FixedSettings(AGENT, sections),
        {
            mark: make_repository(tmp_path, state, runner, mark, tokens[mark])
            for mark in (FIRST, SECOND)
        },
    )


@dataclass(frozen=True)
class Played:
    """The instance after three rounds, and the commands each round started."""

    instance: TwoRepositories
    rounds: list[tuple[str, list[RecordedCall]]]


@pytest.fixture(scope="module")
def played(tmp_path_factory: pytest.TempPathFactory) -> Played:
    """A round on the first, on the second, and on the first again.

    Played once: each round makes some fifty git calls, and no test changes it.
    """
    instance = two_repositories(
        tmp_path_factory.mktemp("two"),
        {mark: f"token of {mark}" for mark in (FIRST, SECOND)},
    )
    rounds: list[tuple[str, list[RecordedCall]]] = []
    for mark, number in ((FIRST, 1), (SECOND, 1), (FIRST, 2)):
        rounds.append((mark, instance.round_of(mark, number)))
        instance.by_mark[mark].pushed_head()
    return Played(instance, rounds)


def as_text(call: RecordedCall) -> str:
    """Everything a command was given."""
    return json.dumps([call.argv, call.env, str(call.cwd), call.stdin_text])


def commands_of(calls: Sequence[RecordedCall], mark: str) -> list[str]:
    """The arguments of the commands that are not git's, without the mark."""
    return [
        call.argv[-1].removesuffix(f"-{mark}")
        for call in calls
        if call.argv[0] != "git"
    ]


def test_no_round_holds_anything_of_the_other_repository(played: Played) -> None:
    for mark, calls in played.rounds:
        other = SECOND if mark == FIRST else FIRST
        assert not [call.argv for call in calls if other in as_text(call)]

    for mark, repository in played.instance.by_mark.items():
        other = SECOND if mark == FIRST else FIRST
        assert other not in "".join(repository.worker.prompts)
        assert other not in repr(repository.host.calls)
        assert other not in repr(repository.host.comments)


def test_each_round_ran_its_own_settings_in_order(played: Played) -> None:
    for mark, calls in played.rounds:
        assert commands_of(calls, mark) == [
            "setup",
            "worker",
            "review",
            "worker",
            "check",
        ]


def test_tokens_and_model_sign_ins_reach_only_what_needs_them(played: Played) -> None:
    for mark, calls in played.rounds:
        signed_in = [call for call in calls if call.env and TOKEN in call.env]
        assert {git_subcommand(call) for call in signed_in} | {"clone"} == NETWORK
        tokens = {call.env[TOKEN] for call in signed_in if call.env}
        assert tokens == {f"token of {mark}"}
        with_model = [call for call in calls if call.env and MODEL_SIGN_IN in call.env]
        assert commands_of(with_model, mark) == ["worker", "review", "worker"]
        assert len(with_model) == 3


def test_each_repository_gets_its_own_commits_and_record(played: Played) -> None:
    for mark, repository in played.instance.by_mark.items():
        base = git(repository.origin, "rev-parse", "main", env=repository.env).strip()
        shown = git(
            repository.origin,
            "log",
            "--format=%ae|%ce",
            f"{base}..{PULL_BRANCH}",
            env=repository.env,
        )
        address = f"{mark}@example.invalid"
        assert set(shown.split()) == {f"{address}|{address}"}
        text = git(
            repository.origin, "show", f"{PULL_BRANCH}:file.txt", env=repository.env
        )
        first, *edits = text.splitlines()
        assert first == "one" and edits
        assert all(mark in line for line in edits)
        (record,) = repository.host.comments
        assert record.author_login == AGENT


def test_nothing_of_a_job_is_left(played: Played) -> None:
    instance = played.instance
    for repository in instance.by_mark.values():
        paths = WorkspacePaths(instance.state, repository.ref)
        assert not paths.job.directory.exists()
        assert not paths.worktree.exists()
    assert not [path for path in jobs_dir(instance.state).rglob("*") if path.is_file()]


def test_one_token_for_both_would_be_found(tmp_path: Path) -> None:
    """The first test can fail: it finds a token given to the wrong repository."""
    shared = f"token of {FIRST}"
    instance = two_repositories(tmp_path, {FIRST: shared, SECOND: shared})

    calls = instance.round_of(SECOND, 1)

    found = [call for call in calls if FIRST in as_text(call)]
    assert {git_subcommand(call) for call in found} == NETWORK
