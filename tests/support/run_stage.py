"""A whole `run_round` over a local origin, a recording host and a scripted worker."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from review_agent.host.port import PullRequestComment, SubmittedReview
from review_agent.process import CommandRunner
from review_agent.round import RoundRun, run_round
from review_agent.round_record import (
    SCHEMA_VERSION,
    Round,
    RoundRecord,
    RoundState,
    find_round_record,
    render_round_record,
)
from tests.support.config_text import section
from tests.support.findings import CREATED_AT
from tests.support.recording_host import RecordingHost
from tests.support.round_helpers import (
    NOW,
    fixed_clock,
    host_for,
    open_thread,
    round_workspace,
)
from tests.support.scripted_worker import ScriptedWorker, Step, answer_message, write
from tests.support.workspace_setup import REF, LocalWorkspace

REVIEWER = "reviewer"
REVIEW_ID = "PRR_1"
RUN_URL = f"https://{REF.host}/{REF.owner}/{REF.repository}/pull/{REF.number}"


@dataclass
class RunStage:
    """Everything one test's runs share; the worker's steps span its runs."""

    local: LocalWorkspace
    host: RecordingHost
    config: Path
    worker: ScriptedWorker = field(default_factory=lambda: ScriptedWorker([]))

    def run(
        self,
        *,
        dry_run: bool = False,
        unattended: bool = False,
        now: Callable[[], datetime] = fixed_clock,
    ) -> RoundRun:
        return run_round(
            RUN_URL,
            self.config,
            self.host,
            self.local.workspace,
            self.worker,
            now,
            dry_run=dry_run,
            unattended=unattended,
        )

    def answers(self, **verdicts: str) -> None:
        """Open a thread per finding and script the worker's one valid answer."""
        self.host.threads += [open_thread(thread_id) for thread_id in verdicts]
        entries = {key: (value, f"On {key}.") for key, value in verdicts.items()}
        edit = write("file.txt", "two\n") if "fixed" in verdicts.values() else None
        self.worker.steps.append(Step(answer_message(**entries), edit))

    def review(self, review_id: str = REVIEW_ID, author: str = REVIEWER) -> None:
        """Add a submitted review; each is later than the ones before it."""
        submitted = NOW.replace(hour=len(self.host.reviews))
        self.host.reviews.append(SubmittedReview(review_id, author, submitted))

    def seed(self, *rounds: Round) -> None:
        """Put a record comment holding `rounds` on the pull request."""
        record = RoundRecord(schema_version=SCHEMA_VERSION, rounds=list(rounds))
        comment = PullRequestComment(
            "IC_seed",
            self.host.operator.login,
            render_round_record(record),
            CREATED_AT,
            f"{RUN_URL}#issuecomment-seed",
        )
        self.host.comments.append(comment)

    def rounds(self) -> list[Round]:
        """The rounds the host's record comment holds."""
        lookup = find_round_record(self.host.comments, self.host.operator)
        assert lookup.error is None
        return [] if lookup.record is None else lookup.record.rounds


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
    tmp_path: Path, runner: CommandRunner | None = None, keys: str = ""
) -> RunStage:
    """A stage whose section also holds the TOML lines in `keys`."""
    local = round_workspace(tmp_path, runner)
    config = tmp_path / "config.toml"
    key = f"{REF.host}/{REF.owner}/{REF.repository}"
    config.write_text(section(key, f'["{REVIEWER}"]') + keys, encoding="utf-8")
    return RunStage(local, host_for(local), config)
