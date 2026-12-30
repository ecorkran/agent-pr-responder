"""What a watcher test shares: a workspace, several pull requests and a clock."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path

from agent_pr_responder.host.port import Operator
from agent_pr_responder.settings_source import ConfigSettingsSource
from agent_pr_responder.utc_time import format_utc
from agent_pr_responder.watch import Watcher
from tests.support.config_text import section, watch_table
from tests.support.host_setup import REVIEWER
from tests.support.pull_request_hosts import PullRequestHosts
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.round_helpers import NOW, round_workspace
from tests.support.scripted_worker import ScriptedWorker
from tests.support.workspace_setup import REF, LocalWorkspace, pull_request

POLL_SECONDS = 120
REPOSITORY_KEY = f"{REF.host}/{REF.owner}/{REF.repository}"
# What an examination reads of one pull request, in order.
EXAMINATION = [
    HostMethod.READ_PULL_REQUEST,
    HostMethod.READ_COMMENTS,
    HostMethod.READ_REVIEWS,
]


def watch_line(host: RecordingHost, rest: str) -> str:
    """The line a watcher prints at `NOW` for the host's pull request."""
    return f"{format_utc(NOW)}  {host.pull_request.url}  {rest}"


@dataclass
class MovableClock:
    """A clock that moves only when a test moves it."""

    time: datetime = NOW

    def now(self) -> datetime:
        """The clock's time."""
        return self.time

    def advance(self, seconds: float) -> None:
        """Move the clock forward."""
        self.time += timedelta(seconds=seconds)


@dataclass
class WatchStage:
    """Everything one test's polls share; the worker's steps span its rounds."""

    local: LocalWorkspace
    hosts: PullRequestHosts
    config: Path
    worker: ScriptedWorker = field(default_factory=lambda: ScriptedWorker([]))
    lines: list[str] = field(default_factory=list[str])
    clock: MovableClock = field(default_factory=MovableClock)

    def watcher(self, *, dry_run: bool = False) -> Watcher:
        """A watcher over this stage; one watcher remembers what it printed."""
        return Watcher(
            self.config,
            ConfigSettingsSource(self.config),
            self.hosts,
            self.local.workspace,
            self.worker,
            self.clock.now,
            self.lines.append,
            dry_run=dry_run,
        )

    def configure(self, *keys: str, poll_seconds: int | None = POLL_SECONDS) -> None:
        """Write a section for each repository key, and the `watch` table.

        With `poll_seconds` None the file has no `watch` table.
        """
        sections = "".join(section(key, f'["{REVIEWER}"]') for key in keys)
        table = "" if poll_seconds is None else watch_table(poll_seconds)
        self.config.write_text(f"[repositories]\n{sections}{table}", encoding="utf-8")

    def break_configuration(self) -> None:
        """Leave a configuration file that is not TOML."""
        self.config.write_text("not toml [", encoding="utf-8")


def watch_stage(tmp_path: Path, *keys: str) -> WatchStage:
    """A stage with no pull request yet, configured for `keys`.

    With no key, the configuration holds the repository of `REF`. Every
    repository clones the one local origin.
    """
    local = round_workspace(tmp_path)
    login = pull_request(local.head).author_login
    assert login is not None
    hosts = PullRequestHosts(Operator(REF.host, login), local.origin, local.env)
    stage = WatchStage(local, hosts, tmp_path / "config.toml")
    stage.configure(*(keys or (REPOSITORY_KEY,)))
    return stage
