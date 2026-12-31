"""A whole `run_round` over a local origin, a recording host and a scripted worker."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from agent_pr_responder.host.credentials import HostCredentials
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.round import RoundRun, run_round
from agent_pr_responder.round_record import Round, RoundState
from agent_pr_responder.settings_source import ConfigSettingsSource, SettingsSource
from agent_pr_responder.worker import Worker
from agent_pr_responder.workspace import CommitIdentity
from tests.support.config_text import section
from tests.support.host_setup import (
    REVIEW_ID,
    REVIEWER,
    add_review,
    answer_threads,
    recorded_rounds,
    seed_record,
)
from tests.support.recording_host import RecordingHost
from tests.support.round_helpers import NOW, fixed_clock, host_for, round_workspace
from tests.support.scripted_worker import ScriptedWorker
from tests.support.workspace_setup import REF, LocalWorkspace

RUN_URL = f"https://{REF.host}/{REF.owner}/{REF.repository}/pull/{REF.number}"


@dataclass
class RunStage:
    """Everything one test's runs share; the worker's steps span its runs."""

    local: LocalWorkspace
    host: RecordingHost
    config: Path
    settings: SettingsSource
    worker: ScriptedWorker = field(default_factory=lambda: ScriptedWorker([]))

    def run(
        self,
        *,
        dry_run: bool = False,
        unattended: bool = False,
        now: Callable[[], datetime] = fixed_clock,
    ) -> RoundRun:
        return self.run_with(
            self.worker, dry_run=dry_run, unattended=unattended, now=now
        )

    def run_with(
        self,
        worker: Worker,
        *,
        dry_run: bool = False,
        unattended: bool = False,
        now: Callable[[], datetime] = fixed_clock,
    ) -> RoundRun:
        """Run a round with another worker than the stage's own."""
        return run_round(
            RUN_URL,
            self.settings,
            self.host,
            self.local.workspace,
            worker,
            now,
            dry_run=dry_run,
            unattended=unattended,
        )

    def answers(self, **verdicts: str) -> None:
        """Open a thread per finding and script the worker's one valid answer."""
        answer_threads(self.host, self.worker, verdicts)

    def review(self, review_id: str = REVIEW_ID, author: str = REVIEWER) -> None:
        """Add a submitted review; each is later than the ones before it."""
        add_review(self.host, review_id, author)

    def seed(self, *rounds: Round) -> None:
        """Put a record comment holding `rounds` on the pull request."""
        seed_record(self.host, *rounds)

    def rounds(self) -> list[Round]:
        """The rounds the host's record comment holds."""
        return recorded_rounds(self.host)


def recorded_round(
    number: int,
    state: RoundState,
    started_at: datetime = NOW,
    review_id: str | None = None,
) -> Round:
    """A round as an earlier run left it."""
    return Round(
        number=number,
        state=state,
        review_id=review_id,
        head_before="h",
        started_at=started_at,
    )


def run_stage(
    tmp_path: Path,
    runner: CommandRunner | None = None,
    keys: str = "",
    *,
    credentials: HostCredentials | None = None,
    commit_identity: CommitIdentity | None = None,
) -> RunStage:
    """A stage whose section also holds the TOML lines in `keys`."""
    local = round_workspace(
        tmp_path, runner, credentials=credentials, commit_identity=commit_identity
    )
    config = tmp_path / "config.toml"
    key = f"{REF.host}/{REF.owner}/{REF.repository}"
    config.write_text(section(key, f'["{REVIEWER}"]') + keys, encoding="utf-8")
    return RunStage(local, host_for(local), config, ConfigSettingsSource(config))
