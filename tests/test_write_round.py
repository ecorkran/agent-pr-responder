from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import pytest

from agent_pr_responder.config import RepositoryConfig
from agent_pr_responder.errors import (
    HostError,
    HostWriteError,
    PushFailedError,
    WorkspaceError,
)
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.round import (
    PreparedRound,
    WriteKind,
    WrittenRound,
    prepare_round,
    write_round,
)
from agent_pr_responder.round.review_request import ReviewRequestReason
from agent_pr_responder.round_record import (
    Round,
    RoundRecordWriter,
    RoundState,
    Verdict,
    find_round_record,
)
from agent_pr_responder.workspace import Worktree
from tests.support.findings import finding
from tests.support.git_repos import commit_file, git
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.round_helpers import (
    NOW,
    PushThenTimeout,
    branch_head,
    host_for,
    open_thread,
    round_workspace,
    rounds_written,
)
from tests.support.round_setup import repository
from tests.support.scripted_worker import ScriptedWorker, Step, answer_message, write
from tests.support.workspace_setup import (
    OPERATOR_EMAIL,
    OPERATOR_NAME,
    PULL_BRANCH,
    LocalWorkspace,
    locked_worktree,
)

REVIEWER = "second-reader"


@dataclass
class Stage:
    """One round up to `write_round`, over a local origin and a recording host."""

    local: LocalWorkspace
    host: RecordingHost
    section: RepositoryConfig
    verdicts: dict[str, str]
    written: WrittenRound = field(default_factory=WrittenRound)
    prepared: PreparedRound | None = None

    def run(self, before_write: Callable[[Worktree], None] | None = None) -> None:
        findings = [finding(thread_id, "file.txt", 1) for thread_id in self.verdicts]
        entries = {key: (value, f"On {key}.") for key, value in self.verdicts.items()}
        edit = write("file.txt", "two\n") if "fixed" in self.verdicts.values() else None
        worker = ScriptedWorker([Step(answer_message(**entries), edit)])
        request = self.host.pull_request
        participants = self.host.participants
        writer = RoundRecordWriter(
            self.host,
            request.ref,
            participants,
            request.id,
            find_round_record([], participants),
        )
        started = Round(
            number=1,
            state=RoundState.STARTED,
            review_id="PRR_1",
            review_submitted_at=NOW,
            head_before=self.local.head,
            started_at=NOW,
        )
        with locked_worktree(self.local.workspace, request) as worktree:
            self.prepared = prepare_round(
                findings, self.section, worktree, worker, None
            )
            assert self.prepared.failure is None
            if before_write is not None:
                before_write(worktree)
            write_round(
                worktree=worktree,
                pull_request=request,
                prepared=self.prepared,
                findings=findings,
                writer=writer,
                host=self.host,
                started=started,
                repository=self.section,
                identity=self.local.workspace.read_commit_identity(),
                pushes_bring_review=None,
                written=self.written,
            )

    def record(self) -> Round:
        """The round as the host's record comment holds it."""
        lookup = find_round_record(self.host.comments, self.host.participants)
        assert lookup.record is not None
        (only,) = lookup.record.rounds
        return only

    def replies(self) -> list[object]:
        return [
            call.arguments[0]
            for call in self.host.writes()
            if call.method is HostMethod.REPLY_TO_THREAD
        ]


def stage(
    tmp_path: Path, runner: CommandRunner | None = None, **verdicts: str
) -> Stage:
    local = round_workspace(tmp_path, runner)
    host = host_for(local)
    host.threads = [open_thread(thread_id) for thread_id in verdicts]
    section = repository(request_review_from=REVIEWER)
    return Stage(local, host, section, verdicts)


def test_full_round_writes_in_order(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed", T2="rejected")
    round_.run()
    pushed = branch_head(round_.local)
    assert round_.host.methods() == [
        HostMethod.CREATE_COMMENT,
        HostMethod.READ_BRANCH_HEAD,
        HostMethod.UPDATE_COMMENT,
        HostMethod.REPLY_TO_THREAD,
        HostMethod.RESOLVE_THREAD,
        HostMethod.REPLY_TO_THREAD,
        HostMethod.RESOLVE_THREAD,
        HostMethod.REQUEST_REVIEW,
        HostMethod.UPDATE_COMMENT,
    ]
    started, with_head, finished = rounds_written(round_.host)
    assert (started.state, started.head_after) == (RoundState.STARTED, None)
    assert started.verdicts == {"T1": Verdict.FIXED, "T2": Verdict.REJECTED}
    assert (with_head.state, with_head.head_after) == (RoundState.STARTED, pushed)
    assert (finished.state, finished.head_after) == (RoundState.FINISHED, pushed)
    assert finished.review_id == "PRR_1"
    assert round_.host.review_requests == [REVIEWER]
    assert [thread.is_resolved for thread in round_.host.threads] == [True, True]


def test_full_round_fills_what_was_written(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed", T2="rejected")
    round_.run()
    written = round_.written
    assert written.writes == [
        WriteKind.ROUND_STARTED,
        WriteKind.PUSH,
        WriteKind.REPLIES,
        WriteKind.REVIEW_DECISION,
        WriteKind.ROUND_FINISHED,
    ]
    assert (written.replied, written.resolved) == (2, 2)
    assert written.commit == branch_head(round_.local)
    assert written.record_url == round_.host.comments[0].url
    assert written.review_request is not None
    assert written.review_request.reviewer == REVIEWER
    assert written.round == round_.record()


def test_pushed_commit_is_the_change_by_the_operator(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed")
    round_.run()
    assert round_.prepared is not None and round_.prepared.change is not None
    shown = git(
        round_.local.origin,
        "log",
        "-1",
        "--format=%P%n%T%n%an <%ae>%n%cn <%ce>%n%B",
        PULL_BRANCH,
        env=round_.local.env,
    ).splitlines()
    identity = f"{OPERATOR_NAME} <{OPERATOR_EMAIL}>"
    assert shown[:4] == [
        round_.local.head,
        round_.prepared.change.tree,
        identity,
        identity,
    ]
    assert shown[4] == "fix: address review findings (agent-pr-responder round 1)"


def test_all_rejected_makes_no_commit_and_asks_no_review(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="rejected", T2="rejected")
    round_.run()
    assert branch_head(round_.local) == round_.local.head
    assert round_.written.commit is None
    assert HostMethod.READ_BRANCH_HEAD not in round_.host.methods()
    assert round_.replies() == ["T1", "T2"]
    assert [thread.is_resolved for thread in round_.host.threads] == [True, True]
    assert round_.record().state is RoundState.FINISHED
    assert round_.record().head_after is None
    assert round_.host.review_requests == []
    assert round_.written.review_request is not None
    assert round_.written.review_request.reason is ReviewRequestReason.NOTHING_PUSHED


def test_needs_person_is_replied_and_left_open(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed", T2="needs_person")
    round_.run()
    assert round_.replies() == ["T1", "T2"]
    assert [thread.is_resolved for thread in round_.host.threads] == [True, False]
    record = round_.record()
    assert record.state is RoundState.HANDED_TO_PERSON
    assert record.reason == "1 of 2 findings needs a person"
    assert round_.written.hand_off_reason == record.reason
    assert round_.written.writes[-1] is WriteKind.HANDED_TO_PERSON
    assert (round_.written.replied, round_.written.resolved) == (2, 1)
    assert round_.host.review_requests == []


def test_moved_branch_fails_the_push_before_any_reply(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed")

    def move_the_branch(worktree: Worktree) -> None:
        local = round_.local
        moved = commit_file(local.origin, "other.txt", "other\n", local.env)
        git(local.origin, "branch", "-f", PULL_BRANCH, moved, env=local.env)

    with pytest.raises(PushFailedError, match="rejected"):
        round_.run(move_the_branch)
    assert round_.replies() == []
    assert round_.record().head_after is None
    assert round_.written.writes == [WriteKind.ROUND_STARTED]


def test_push_timing_out_after_arriving_goes_on(tmp_path: Path) -> None:
    round_ = stage(tmp_path, PushThenTimeout(), T1="fixed")
    round_.run()
    assert round_.record().head_after == branch_head(round_.local)
    assert round_.record().state is RoundState.FINISHED
    assert round_.replies() == ["T1"]


def test_host_head_not_the_commit_fails_the_push(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed")
    round_.host.branch_heads[PULL_BRANCH] = round_.local.head
    with pytest.raises(PushFailedError, match=f"is at {round_.local.head}"):
        round_.run()
    assert round_.replies() == []
    assert round_.record().head_after is None


def test_missing_branch_after_the_push_fails(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed")
    round_.host.branch_heads[PULL_BRANCH] = None
    with pytest.raises(PushFailedError, match="does not exist"):
        round_.run()


def test_head_read_failing_raises_its_error(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed")
    error = HostError("cannot read the branch")
    round_.host.fail(HostMethod.READ_BRANCH_HEAD, error)
    with pytest.raises(HostError) as raised:
        round_.run()
    assert raised.value is error
    assert round_.replies() == []
    assert round_.record().head_after is None


def test_killed_before_the_first_reply_leaves_the_head(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed")
    round_.host.fail(HostMethod.REPLY_TO_THREAD, KeyboardInterrupt())
    with pytest.raises(KeyboardInterrupt):
        round_.run()
    record = round_.record()
    assert record.state is RoundState.STARTED
    assert record.head_after == branch_head(round_.local)


def test_second_reply_failing_names_its_thread(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed", T2="rejected", T3="rejected")
    error = HostWriteError("the host said no")
    round_.host.fail(HostMethod.REPLY_TO_THREAD, error, on_call=2)
    with pytest.raises(HostWriteError, match="thread T2 failed: the host said no"):
        round_.run()
    assert [thread.is_resolved for thread in round_.host.threads] == [
        True,
        False,
        False,
    ]
    assert round_.replies() == ["T1", "T2"]
    assert (round_.written.replied, round_.written.resolved) == (1, 1)
    assert round_.written.review_request is None
    assert round_.record().state is RoundState.STARTED


def test_changed_clone_raises_before_any_write(tmp_path: Path) -> None:
    round_ = stage(tmp_path, T1="fixed")

    def add_a_ref(worktree: Worktree) -> None:
        git(
            worktree.clone_path,
            "update-ref",
            "refs/heads/planted",
            round_.local.head,
            env=round_.local.env,
        )

    with pytest.raises(WorkspaceError, match="clone changed during the round: refs"):
        round_.run(add_a_ref)
    assert round_.host.writes() == []
    assert branch_head(round_.local) == round_.local.head
