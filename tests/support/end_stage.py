"""`end_pull_request` over a local workspace and a recording host."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from agent_pr_responder.end import EndRun, end_pull_request
from agent_pr_responder.host.port import ChecksState, MergeReadiness, MergeState
from agent_pr_responder.round_record import OutcomeResult, Round, Verdict
from tests.support.end_rounds import finished_round, resolved_thread
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.round_helpers import fixed_clock
from tests.support.run_stage import RUN_URL, RunStage, run_stage

MERGE_KEY = 'merge_method = "squash"\n'
ANSWERED_THREAD = "T1"


@dataclass
class EndStage:
    """One pull request whose loop is over, passing unless a test says not."""

    stage: RunStage

    @property
    def host(self) -> RecordingHost:
        return self.stage.host

    @property
    def head(self) -> str:
        return self.stage.local.head

    def readiness(
        self,
        checks: ChecksState | None = ChecksState.SUCCESS,
        merge_state: MergeState = MergeState.CLEAN,
    ) -> None:
        """What the host reads for the head."""
        self.host.readiness = MergeReadiness(self.head, merge_state, checks)

    def seed_over(self, result: OutcomeResult | None = None) -> Round:
        """A record whose one round pushed nothing, so the loop is over."""
        last = finished_round(
            1,
            head_before=self.head,
            head_after=None,
            verdicts={ANSWERED_THREAD: Verdict.FIXED},
            result=result,
        )
        self.stage.seed(last)
        self.host.threads.append(resolved_thread(ANSWERED_THREAD))
        return last

    def end(self, *, dry_run: bool = False) -> EndRun:
        return end_pull_request(
            RUN_URL,
            self.stage.settings,
            self.host,
            self.stage.local.workspace,
            fixed_clock,
            dry_run=dry_run,
        )

    def merge_calls(self) -> list[object]:
        """The arguments of each `merge` call."""
        return [c.arguments for c in self.host.calls if c.method is HostMethod.MERGE]

    def outcomes(self) -> list[OutcomeResult | None]:
        """The outcome of each round the record holds."""
        return [r.outcome.result if r.outcome else None for r in self.stage.rounds()]


def end_stage(tmp_path: Path, *, merge: bool = False) -> EndStage:
    """A stage with passing readiness; `merge` sets `merge_method` in its section."""
    stage = EndStage(run_stage(tmp_path, keys=MERGE_KEY if merge else ""))
    stage.readiness()
    return stage
