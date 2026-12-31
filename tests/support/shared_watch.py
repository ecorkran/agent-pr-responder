"""A shared instance's pass over a local origin, recording hosts and a script."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from pathlib import Path

from agent_pr_responder.config import Config, load_config, repository_key
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.host.port import Operator
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.repository_access import RepositoryAccess
from agent_pr_responder.round_record import RoundState
from agent_pr_responder.target import RepositoryRef
from agent_pr_responder.team_settings import SharedSettingsSource
from agent_pr_responder.utc_time import format_utc
from agent_pr_responder.watch import SharedWatcher
from agent_pr_responder.work_limit import WorkStarts
from tests.support.app_api import SLUG
from tests.support.git_repos import git
from tests.support.host_setup import add_review, answer_threads, recorded_rounds
from tests.support.pull_request_hosts import PullRequestHosts
from tests.support.recording_host import RecordingHost
from tests.support.round_helpers import round_workspace
from tests.support.scripted_worker import ScriptedWorker
from tests.support.shared_text import SHARED_REPOSITORY, shared_text
from tests.support.watch_stage import MovableClock
from tests.support.workspace_setup import REF, LocalWorkspace

OWNER = "alice"
REVIEWERS = 'reviewers = ["reviewer"]\n'
FIX_KEYS = 'round_limit = 2\nchecks = [["true"]]\n'
LIST_TEXT = REVIEWERS
FIX_TEXT = f'{REVIEWERS}{FIX_KEYS}[defaults]\nrespond = "fix"\n'
MERGE_TEXT = (
    f'{REVIEWERS}{FIX_KEYS}merge_method = "squash"\n'
    '[defaults]\nrespond = "fix"\nmerge = true\n'
)


@dataclass
class SharedStage:
    """What every poll of a test shares; it is the instance to the watcher."""

    local: LocalWorkspace
    hosts: PullRequestHosts
    config_path: Path
    worker: ScriptedWorker = field(default_factory=lambda: ScriptedWorker([]))
    lines: list[str] = field(default_factory=list[str])
    clock: MovableClock = field(default_factory=MovableClock)
    # Each repository and purpose that was reached, in order.
    reached: list[tuple[str, TokenPurpose]] = field(
        default_factory=list[tuple[str, TokenPurpose]]
    )

    @property
    def settings(self) -> SharedSettingsSource:
        """The settings, from the stage's file and its hosts."""
        return SharedSettingsSource(
            self.config_path, lambda: self.load_config().shared_instance()
        )

    @property
    def starts(self) -> WorkStarts:
        """The count of jobs in the stage's state directory."""
        return WorkStarts(self.local.paths.state_dir, self.clock.now)

    def load_config(self) -> Config:
        """The stage's configuration."""
        return load_config(self.config_path)

    def access(self, ref: RepositoryRef, purpose: TokenPurpose) -> RepositoryAccess:
        """The stage's hosts and workspace, noting who asked."""
        self.reached.append((repository_key(ref), purpose))
        return RepositoryAccess(self.hosts, self.local.workspace)

    def configure(self, repositories: Mapping[str, int] | None = None) -> None:
        """Write the service's file, with each repository's daily limit."""
        self.config_path.write_text(shared_text(repositories), encoding="utf-8")

    def set_team_file(self, text: str | None, key: str = SHARED_REPOSITORY) -> None:
        """Put a repository's settings file on its default branch, or remove it."""
        if text is None:
            self.hosts.settings_texts.pop(key, None)
        else:
            self.hosts.settings_texts[key] = text

    def open(
        self,
        number: int = 1,
        author: str | None = OWNER,
        *,
        repository: str = REF.repository,
        **fields: bool,
    ) -> RecordingHost:
        """Open a pull request by `author`; an app may not see a permission."""
        host = self.hosts.add(replace(REF, repository=repository, number=number))
        host.pull_request = replace(
            host.pull_request,
            author_login=author,
            viewer_permission=None,
            **fields,
        )
        return host

    def watcher(self, *, dry_run: bool = False) -> SharedWatcher:
        """A watcher over this stage; one watcher remembers what it printed."""
        return SharedWatcher(
            self,
            self.worker,
            self.clock.now,
            self.lines.append,
            dry_run=dry_run,
        )

    def line(self, host: RecordingHost, rest: str) -> str:
        """The line printed now for a pull request."""
        return f"{format_utc(self.clock.time)}  {host.pull_request.url}  {rest}"


def shared_stage(
    tmp_path: Path,
    team_file: str | None = FIX_TEXT,
    runner: CommandRunner | None = None,
) -> SharedStage:
    """A stage with one repository, its settings file and no pull request yet."""
    local = round_workspace(tmp_path, runner)
    hosts = PullRequestHosts(
        Operator(REF.host, SLUG), local.origin, local.env, writes_as_app=True
    )
    stage = SharedStage(local, hosts, tmp_path / "config.toml")
    stage.configure()
    stage.set_team_file(team_file)
    return stage


def due(
    stage: SharedStage,
    number: int = 1,
    author: str = "alice",
    repository: str = REF.repository,
) -> RecordingHost:
    """A pull request with a review that the worker's script answers."""
    host = stage.open(number, author, repository=repository)
    add_review(host)
    answer_threads(host, stage.worker, {f"T{number}": "fixed"})
    return host


def rounds_of(host: RecordingHost) -> list[RoundState]:
    return [round_.state for round_ in recorded_rounds(host)]


def pushed(stage: SharedStage, number: int) -> bool:
    """Whether the branch of pull request `number` has moved."""
    local = stage.local
    found = git(local.origin, "rev-parse", f"branch-{number}", env=local.env)
    return found.strip() != local.head
