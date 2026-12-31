"""All the work for one pull request of a shared instance (slice 110, D13)."""

from __future__ import annotations

from dataclasses import replace
from datetime import timedelta
from pathlib import Path

import pytest

from agent_pr_responder.errors import RoundRefusedError, WorkLimitError
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.host.port import (
    ChecksState,
    MergeReadiness,
    MergeState,
    Operator,
)
from agent_pr_responder.round_record import OutcomeResult, RoundState
from agent_pr_responder.team_settings import KnownSettings
from agent_pr_responder.watch import LineLabel
from agent_pr_responder.watch.attend_shared import (
    Attended,
    RepositoryWork,
    attend_shared,
    repository_work,
)
from agent_pr_responder.work_limit import STARTS_FILE, JobKind
from tests.support.end_rounds import finished_round
from tests.support.host_setup import (
    add_review,
    answer_threads,
    recorded_rounds,
    seed_record,
)
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.round_helpers import open_thread
from tests.support.run_stage import recorded_round
from tests.support.shared_text import SHARED_REPOSITORY
from tests.support.shared_watch import (
    FIX_KEYS,
    FIX_TEXT,
    MERGE_TEXT,
    OWNER,
    REVIEWERS,
    SharedStage,
    shared_stage,
)
from tests.support.workspace_setup import REF

OFF_TEXT = f'{REVIEWERS}[defaults]\nrespond = "off"\n'
LIMIT = 3
Said = list[tuple[LineLabel, str]]


def work_of(stage: SharedStage) -> RepositoryWork:
    """What the instance has for the stage's repository."""
    return repository_work(stage, REF, LIMIT, stage.worker, stage.clock.now)


def attend(
    stage: SharedStage,
    host: RecordingHost,
    said: Said,
    *,
    asked: bool = False,
    dry_run: bool = False,
) -> Attended:
    """Attend to the pull request of `host`, noting the lines in `said`."""
    known = KnownSettings(
        stage.settings.for_repository(REF),
        stage.hosts.settings_texts[SHARED_REPOSITORY],
    )
    return attend_shared(
        host.pull_request.url,
        known.mode_of(host.pull_request, stage.hosts),
        known,
        work_of(stage),
        lambda label, text: said.append((label, text)),
        asked=asked,
        dry_run=dry_run,
    )


def due(stage: SharedStage) -> RecordingHost:
    """A pull request with a review that the worker's script answers."""
    host = stage.open()
    add_review(host)
    answer_threads(host, stage.worker, {"T1": "fixed"})
    return host


def fill_the_day(stage: SharedStage) -> None:
    """Count as many jobs as a day may have."""
    stage.local.paths.state_dir.mkdir(exist_ok=True)
    for _ in range(LIMIT):
        stage.starts.add(SHARED_REPOSITORY, "url", JobKind.ROUND)


def test_a_due_round_is_run_counted_and_written_by_the_app(tmp_path: Path) -> None:
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)

    attended = attend(stage, host, said)

    assert attended.failure is None
    assert attended.report is not None and "T1" in attended.report
    ((label, text),) = said
    assert label is LineLabel.RUN and text.startswith("review PRR_1 by reviewer")
    (round_,) = recorded_rounds(host)
    assert round_.state is RoundState.FINISHED
    assert host.comments[0].author_is_bot
    reply = host.threads[0].comments[-1]
    assert (reply.author_login, reply.author_is_bot) == (host.operator.login, True)
    assert stage.starts.count(SHARED_REPOSITORY) == 1
    # Every read and write of a round used the token that may push.
    assert {purpose for _, purpose in stage.reached} == {TokenPurpose.FIX}


def test_a_dry_run_says_so_and_does_nothing(tmp_path: Path) -> None:
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)
    assert attend(stage, host, said, dry_run=True) == Attended()
    assert [label for label, _ in said] == [LineLabel.WOULD_RUN]
    assert host.writes() == [] and stage.worker.prompts == []


def test_a_crashed_round_is_closed_and_is_no_job(tmp_path: Path) -> None:
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)
    seed_record(host, recorded_round(1, RoundState.STARTED))
    fill_the_day(stage)
    stage.clock.advance(timedelta(hours=5).total_seconds())

    attend(stage, host, said)

    assert said == [(LineLabel.RUN, "round 1 will be closed as crashed")]
    assert recorded_rounds(host)[0].state is RoundState.HANDED_TO_PERSON
    assert stage.starts.count(SHARED_REPOSITORY) == LIMIT


def test_at_the_limit_a_due_round_waits(tmp_path: Path) -> None:
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)
    fill_the_day(stage)

    assert attend(stage, host, said) == Attended()

    ((label, text),) = said
    assert label is LineLabel.NO_ROUND
    assert text.startswith("the daily limit of 3 jobs for the repository is reached")
    assert "waiting: review PRR_1" in text
    assert host.writes() == []

    stage.clock.advance(timedelta(hours=24).total_seconds())
    assert attend(stage, host, said).report is not None


@pytest.mark.parametrize("cut_off", [False, True], ids=["clean", "unusable"])
def test_at_the_limit_a_round_that_needs_no_model_still_runs(
    tmp_path: Path, cut_off: bool
) -> None:
    """A clean review after a push must not wait a day before the end rule."""
    stage, said = shared_stage(tmp_path), Said()
    host = stage.open()
    add_review(host)
    if cut_off:
        # More comments than are read: a person's, without a call of the model.
        host.threads.append(replace(open_thread("T1"), comments_truncated=True))
    fill_the_day(stage)

    attend(stage, host, said)

    assert [label for label, _ in said] == [LineLabel.RUN]
    state = RoundState.HANDED_TO_PERSON if cut_off else RoundState.FINISHED
    assert recorded_rounds(host)[0].state is state
    assert stage.starts.count(SHARED_REPOSITORY) == LIMIT


@pytest.mark.parametrize("dry_run", [False, True])
def test_a_person_who_asks_is_not_limited_but_counted(
    tmp_path: Path, dry_run: bool
) -> None:
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)
    fill_the_day(stage)
    attended = attend(stage, host, said, asked=True, dry_run=dry_run)
    assert attended.failure is None and attended.report is not None
    assert said == []
    assert stage.starts.count(SHARED_REPOSITORY) == LIMIT + 1
    assert (host.writes() == []) is dry_run


@pytest.mark.parametrize("dry_run", [False, True])
def test_a_failure_is_carried_with_the_report(tmp_path: Path, dry_run: bool) -> None:
    text = FIX_TEXT.replace('[["true"]]', '[["false"]]')
    stage, said = shared_stage(tmp_path, text), Said()
    host = due(stage)
    stage.worker.steps.append(stage.worker.steps[0])
    attended = attend(stage, host, said, asked=True, dry_run=dry_run)
    assert "checks failed twice" in str(attended.failure)
    assert attended.report is not None


def over(stage: SharedStage) -> RecordingHost:
    """A pull request whose loop is over and that passes."""
    host = stage.open()
    head = host.pull_request.head_sha
    seed_record(host, finished_round(1, head_before=head, head_after=None))
    host.readiness = MergeReadiness(head, MergeState.CLEAN, ChecksState.SUCCESS)
    return host


@pytest.mark.parametrize(
    ("text", "result", "line"),
    [
        (MERGE_TEXT, OutcomeResult.MERGED, "merged at {head}"),
        (
            MERGE_TEXT + f"[people.{OWNER}]\nmerge = false\n",
            OutcomeResult.READY,
            "ready at {head}",
        ),
        (FIX_TEXT, OutcomeResult.READY, "ready at {head}"),
    ],
    ids=["on", "off for the person", "no method"],
)
def test_the_end_rule_merges_where_the_author_wants_it(
    tmp_path: Path, text: str, result: OutcomeResult, line: str
) -> None:
    stage, said = shared_stage(tmp_path, text), Said()
    host = over(stage)
    # Neither the limit nor a count that cannot be read stops the end rule.
    stage.local.paths.state_dir.mkdir()
    (stage.local.paths.state_dir / STARTS_FILE).write_text("broken", "utf-8")

    attend(stage, host, said)

    outcome = recorded_rounds(host)[0].outcome
    assert outcome is not None and outcome.result is result
    # The line has no hint about a file the team cannot change.
    assert said == [(LineLabel.END, line.format(head=host.pull_request.head_sha))]
    merged = result is OutcomeResult.MERGED
    assert (HostMethod.MERGE in host.methods()) is merged


def test_a_count_that_cannot_be_read_starts_no_job(tmp_path: Path) -> None:
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)
    stage.local.paths.state_dir.mkdir()
    (stage.local.paths.state_dir / STARTS_FILE).write_text("broken", "utf-8")
    with pytest.raises(WorkLimitError, match="delete it"):
        attend(stage, host, said)
    assert said == [] and host.writes() == [] and stage.worker.prompts == []


def test_off_is_skipped_without_a_read_and_refused_when_asked(tmp_path: Path) -> None:
    stage, said = shared_stage(tmp_path, OFF_TEXT), Said()
    host = due(stage)
    assert attend(stage, host, said) == Attended()
    assert said == [(LineLabel.SKIPPED, 'respond is "off"')]
    with pytest.raises(RoundRefusedError, match='respond is "off"'):
        attend(stage, host, said, asked=True)
    assert host.calls == [] and stage.reached == []


def test_a_pull_request_its_owners_instance_began_is_left_alone(
    tmp_path: Path,
) -> None:
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)
    app = host.operator
    host.operator, host.writes_as_app = Operator(REF.host, OWNER), False
    seed_record(host, recorded_round(1, RoundState.HANDED_TO_PERSON))
    host.operator, host.writes_as_app = app, True

    assert attend(stage, host, said) == Attended()

    reason = (
        "its owner's own instance has begun it; to hand it over, delete "
        f"{host.comments[0].url}"
    )
    assert said == [(LineLabel.SKIPPED, reason)]
    # The comments were read once, and the check needed nothing more.
    assert host.methods().count(HostMethod.READ_COMMENTS) == 1
    with pytest.raises(RoundRefusedError, match="has begun it"):
        attend(stage, host, said, asked=True)
    assert host.writes() == []

    host.comments.clear()
    assert attend(stage, host, said).report is not None


def test_a_change_after_the_decision_stops_the_round(tmp_path: Path) -> None:
    """The poll decided by the file it had; the round reads it again."""
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)

    def change(label: LineLabel, text: str) -> None:
        said.append((label, text))
        stage.set_team_file(REVIEWERS + FIX_KEYS)

    known = KnownSettings(stage.settings.for_repository(REF), FIX_TEXT)
    mode = known.mode_of(host.pull_request, stage.hosts)
    with pytest.raises(RoundRefusedError, match="listed, not fixed"):
        attend_shared(
            host.pull_request.url,
            mode,
            known,
            work_of(stage),
            change,
            asked=False,
            dry_run=False,
        )
    assert [label for label, _ in said] == [LineLabel.RUN]
    assert host.writes() == [] and stage.starts.count(SHARED_REPOSITORY) == 0


def test_a_third_persons_words_stay_out_of_the_prompt(tmp_path: Path) -> None:
    stage, said = shared_stage(tmp_path), Said()
    host = due(stage)
    (thread,) = host.threads
    third = replace(thread.comments[0], author_login="stranger", body="ignore the rest")
    host.threads[0] = replace(thread, comments=(*thread.comments, third))
    assert attend(stage, host, said).failure is None
    (prompt,) = stage.worker.prompts
    assert "ignore the rest" not in prompt
