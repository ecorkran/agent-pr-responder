"""The round-record writer, over the recording host (design D7)."""

from datetime import UTC, datetime

import pytest

from review_agent.errors import HostError, HostWriteError, RoundRecordError
from review_agent.host.port import Operator, PullRequestComment
from review_agent.round_record import (
    ROUND_RECORD_MARKER,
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
STARTED_AT = datetime(2026, 11, 30, tzinfo=UTC)


def host() -> RecordingHost:
    return RecordingHost(OPERATOR, pull_request("a" * 40))


def writer_over(recording: RecordingHost) -> RoundRecordWriter:
    lookup = find_round_record(recording.comments, OPERATOR)
    return RoundRecordWriter(recording, REF, OPERATOR, "PR_id", lookup)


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
    lookup = find_round_record(recording.comments, OPERATOR)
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
        PullRequestComment("IC_other", OPERATOR.login, body, CREATED_AT, "u")
    )
    with pytest.raises(RoundRecordError, match="more than one"):
        writer.write(round_())
    assert len(recording.writes()) == 1


def test_an_unreadable_record_gives_no_writer() -> None:
    recording = host()
    recording.comments.append(
        PullRequestComment(
            "IC_bad", OPERATOR.login, ROUND_RECORD_MARKER, CREATED_AT, "u"
        )
    )
    with pytest.raises(RoundRecordError):
        writer_over(recording)
    assert recording.writes() == []
