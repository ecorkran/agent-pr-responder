"""The round-record writer, over the recording host (design D7)."""

from datetime import UTC, datetime

import pytest

from agent_pr_responder.errors import HostError, HostWriteError, RoundRecordError
from agent_pr_responder.host.port import Operator, PullRequestComment
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_record import (
    ROUND_RECORD_MARKER,
    Outcome,
    OutcomeResult,
    Round,
    RoundRecord,
    RoundRecordWriter,
    RoundState,
    Verdict,
    find_round_record,
    render_round_record,
)
from tests.support.findings import CREATED_AT
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.workspace_setup import REF, pull_request

OPERATOR = Operator("github.com", "operator")
PARTICIPANTS = Participants.for_one_person(OPERATOR)
STARTED_AT = datetime(2026, 11, 30, tzinfo=UTC)


def host() -> RecordingHost:
    return RecordingHost(OPERATOR, pull_request("a" * 40))


def writer_over(recording: RecordingHost) -> RoundRecordWriter:
    lookup = find_round_record(recording.comments, PARTICIPANTS)
    return RoundRecordWriter(recording, REF, PARTICIPANTS, "PR_id", lookup)


def round_(number: int = 1, state: RoundState = RoundState.STARTED) -> Round:
    return Round(
        number=number,
        state=state,
        head_before="a" * 40,
        verdicts={"T1": Verdict.FIXED},
        started_at=STARTED_AT,
    )


def record_on(recording: RecordingHost) -> RoundRecord:
    """The record read back from the host's one record comment."""
    lookup = find_round_record(recording.comments, PARTICIPANTS)
    assert lookup.error is None and lookup.record is not None
    assert len(recording.comments) == 1
    return lookup.record


def test_first_write_creates_then_the_next_updates_that_comment() -> None:
    recording = host()
    writer = writer_over(recording)
    writer.write(round_())
    finished = round_(state=RoundState.FINISHED)
    writer.write(finished)
    assert [call.method for call in recording.writes()] == [
        HostMethod.CREATE_COMMENT,
        HostMethod.UPDATE_COMMENT,
    ]
    assert record_on(recording).rounds == [finished]


def test_an_existing_record_keeps_its_rounds() -> None:
    recording = host()
    first = round_(1, RoundState.FINISHED)
    writer_over(recording).write(first)
    writer_over(recording).write(round_(2))
    writer = writer_over(recording)
    writer.write(round_(2, RoundState.FINISHED))
    writer.write(round_(2, RoundState.FINISHED))
    assert record_on(recording).rounds == [first, round_(2, RoundState.FINISHED)]
    assert recording.methods().count(HostMethod.CREATE_COMMENT) == 1


def test_create_that_failed_after_applying_is_updated_not_repeated() -> None:
    recording = host()
    recording.fail(HostMethod.CREATE_COMMENT, HostWriteError("lost"), after=True)
    writer = writer_over(recording)
    with pytest.raises(HostWriteError, match="lost"):
        writer.write(round_())
    writer.write(round_(state=RoundState.HANDED_TO_PERSON))
    assert [call.method for call in recording.writes()] == [
        HostMethod.CREATE_COMMENT,
        HostMethod.UPDATE_COMMENT,
    ]
    assert record_on(recording).rounds == [round_(state=RoundState.HANDED_TO_PERSON)]


def test_create_that_never_applied_is_created_again() -> None:
    recording = host()
    recording.fail(HostMethod.CREATE_COMMENT, HostWriteError("refused"))
    writer = writer_over(recording)
    with pytest.raises(HostWriteError):
        writer.write(round_())
    writer.write(round_())
    assert record_on(recording).rounds == [round_()]


def test_update_that_failed_after_applying_leaves_one_round() -> None:
    recording = host()
    writer = writer_over(recording)
    writer.write(round_())
    recording.fail(HostMethod.UPDATE_COMMENT, HostWriteError("lost"), after=True)
    finished = round_(state=RoundState.FINISHED)
    with pytest.raises(HostWriteError):
        writer.write(finished)
    writer.write(finished)
    assert record_on(recording).rounds == [finished]


def test_failing_re_read_raises_and_writes_nothing() -> None:
    recording = host()
    writer = writer_over(recording)
    writer.write(round_())
    recording.fail(HostMethod.UPDATE_COMMENT, HostWriteError("lost"))
    with pytest.raises(HostWriteError):
        writer.write(round_(state=RoundState.FINISHED))
    recording.fail(HostMethod.READ_COMMENTS, HostError("unreachable"))
    writes = len(recording.writes())
    with pytest.raises(HostError, match="unreachable"):
        writer.write(round_(state=RoundState.FINISHED))
    assert len(recording.writes()) == writes
    # The writer is still stale, so the write after reads again and goes on.
    writer.write(round_(state=RoundState.FINISHED))
    assert record_on(recording).rounds == [round_(state=RoundState.FINISHED)]


def test_re_read_that_finds_two_records_writes_nothing() -> None:
    recording = host()
    recording.fail(HostMethod.CREATE_COMMENT, HostWriteError("lost"), after=True)
    writer = writer_over(recording)
    with pytest.raises(HostWriteError):
        writer.write(round_())
    body = render_round_record(RoundRecord(schema_version=1, rounds=[]))
    recording.comments.append(
        PullRequestComment("IC_other", PARTICIPANTS.writer, body, CREATED_AT, "u")
    )
    with pytest.raises(RoundRecordError, match="more than one"):
        writer.write(round_())
    assert len(recording.writes()) == 1


def test_an_unreadable_record_gives_no_writer() -> None:
    recording = host()
    recording.comments.append(
        PullRequestComment(
            "IC_bad", PARTICIPANTS.writer, ROUND_RECORD_MARKER, CREATED_AT, "u"
        )
    )
    with pytest.raises(RoundRecordError):
        writer_over(recording)
    assert recording.writes() == []


def ready_outcome() -> Outcome:
    return Outcome(result=OutcomeResult.READY, head="a" * 40, decided_at=STARTED_AT)


def test_write_outcome_sets_the_last_round_only_in_one_update() -> None:
    recording = host()
    writer = writer_over(recording)
    writer.write(round_(1, RoundState.FINISHED))
    writer.write(round_(2, RoundState.FINISHED))
    writes_before = len(recording.writes())
    writer.write_outcome(ready_outcome())
    assert [call.method for call in recording.writes()[writes_before:]] == [
        HostMethod.UPDATE_COMMENT
    ]
    first, second = record_on(recording).rounds
    assert first.outcome is None
    assert second.outcome == ready_outcome()


def test_a_failed_write_outcome_marks_the_writer_stale() -> None:
    recording = host()
    writer = writer_over(recording)
    writer.write(round_(1, RoundState.FINISHED))
    recording.fail(HostMethod.UPDATE_COMMENT, HostWriteError("lost"))
    with pytest.raises(HostWriteError):
        writer.write_outcome(ready_outcome())
    reads = recording.methods().count(HostMethod.READ_COMMENTS)
    writer.write_outcome(ready_outcome())
    assert recording.methods().count(HostMethod.READ_COMMENTS) == reads + 1
    assert record_on(recording).rounds[0].outcome == ready_outcome()


def test_write_outcome_with_no_round_raises_and_calls_no_host() -> None:
    recording = host()
    writer = writer_over(recording)
    with pytest.raises(RoundRecordError, match="no round"):
        writer.write_outcome(ready_outcome())
    assert recording.calls == []


def test_a_round_written_after_an_outcome_has_none_and_the_earlier_keeps_its_own() -> (
    None
):
    recording = host()
    writer = writer_over(recording)
    writer.write(round_(1, RoundState.FINISHED))
    writer.write_outcome(ready_outcome())
    writer.write(round_(2))
    first, second = record_on(recording).rounds
    assert first.outcome == ready_outcome()
    assert second.outcome is None


def test_the_owners_record_is_ignored_when_the_record_is_read_again() -> None:
    recording = host()
    shared = Participants("github.com", PARTICIPANTS.writer, "the-owner")
    body = render_round_record(RoundRecord(schema_version=1, rounds=[round_(7)]))
    of_the_owner = PullRequestComment("IC_owner", "the-owner", body, CREATED_AT, "u")
    recording.comments.append(of_the_owner)
    lookup = find_round_record(recording.comments, shared)
    writer = RoundRecordWriter(recording, REF, shared, "PR_id", lookup)
    recording.fail(HostMethod.CREATE_COMMENT, HostWriteError("lost"), after=True)
    with pytest.raises(HostWriteError):
        writer.write(round_())

    writer.write(round_(state=RoundState.FINISHED))

    found = find_round_record(recording.comments, shared)
    assert found.record is not None
    assert found.record.rounds == [round_(state=RoundState.FINISHED)]
    assert recording.comments[0] == of_the_owner
