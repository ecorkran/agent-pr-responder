from datetime import UTC, datetime, timedelta, timezone

import pytest

from agent_pr_responder.errors import RoundRecordError
from agent_pr_responder.host.port import PullRequestComment
from agent_pr_responder.participants import Participants
from agent_pr_responder.round_record import (
    ROUND_RECORD_MARKER,
    Outcome,
    OutcomeResult,
    Round,
    RoundRecord,
    RoundState,
    Verdict,
    find_round_record,
    parse_round_record,
    render_round_record,
)
from agent_pr_responder.round_record.marker import DETAILS_TAG
from tests.support.replaying_runner import load_fixture

PARTICIPANTS = Participants("github.com", "operator-login", "operator-login")
CREATED = datetime(2026, 11, 22, 12, 0, tzinfo=UTC)
FENCE_REASON = "needs a person: ```python\nprint(1)\n``` and <details>"


def comment(
    body: str, author: str | None = "operator-login", n: int = 1
) -> PullRequestComment:
    return PullRequestComment(
        id=f"IC_{n}",
        author_login=author,
        body=body,
        created_at=CREATED,
        url=f"https://github.com/o/r/pull/1#issuecomment-{n}",
    )


def sample_record() -> RoundRecord:
    return RoundRecord(
        schema_version=1,
        rounds=[
            Round(
                number=1,
                state=RoundState.FINISHED,
                review_id="PRR_1",
                review_submitted_at=CREATED,
                head_before="aaa",
                head_after="bbb",
                verdicts={
                    "T1": Verdict.FIXED,
                    "T2": Verdict.REJECTED,
                    "T3": Verdict.NEEDS_PERSON,
                },
                started_at=CREATED,
            ),
            Round(
                number=2,
                state=RoundState.HANDED_TO_PERSON,
                head_before="bbb",
                reason=FENCE_REASON,
                started_at=CREATED,
            ),
            Round(
                number=3,
                state=RoundState.STARTED,
                head_before="ccc",
                started_at=CREATED,
            ),
        ],
    )


def test_render_then_parse_round_trips() -> None:
    record = sample_record()
    body = render_round_record(record)
    assert parse_round_record(comment(body)) == record
    assert body.splitlines()[0] == ROUND_RECORD_MARKER
    before_details = body.split("<details>")[0]
    assert "print(1)" not in before_details
    assert "needs a person" not in before_details


def test_started_at_rendered_in_utc() -> None:
    offset = datetime(2026, 11, 22, 14, 0, tzinfo=timezone(timedelta(hours=2)))
    record = RoundRecord(
        schema_version=1,
        rounds=[
            Round(
                number=1, state=RoundState.STARTED, head_before="a", started_at=offset
            )
        ],
    )
    body = render_round_record(record)
    assert "2026-11-22T12:00:00Z" in body
    assert "+02:00" not in body


def test_parses_crlf_body() -> None:
    body = render_round_record(sample_record()).replace("\n", "\r\n")
    assert parse_round_record(comment(body)) == sample_record()


def test_parses_with_text_around_block() -> None:
    json_text = sample_record().model_dump_json()
    body = (
        f"{ROUND_RECORD_MARKER}\nintro\n<details>\nmore text\n\n"
        f"  ```\n{json_text}\n  ```\ntrailing words\n</details>\nafter"
    )
    assert parse_round_record(comment(body)) == sample_record()


def block(json_text: str) -> str:
    return f"{ROUND_RECORD_MARKER}\n<details>\n```json\n{json_text}\n```\n</details>"


def test_unknown_key_parses() -> None:
    body = block('{"schema_version": 1, "rounds": [], "extra": true}')
    assert parse_round_record(comment(body)).rounds == []


@pytest.mark.parametrize(
    "body",
    [
        block('{"schema_version": 2, "rounds": []}'),
        block(
            '{"schema_version": 1, "rounds": [{"number": 1, "state": "started", '
            '"head_before": "a", "started_at": "2026-11-22T12:00:00"}]}'
        ),
        f"{ROUND_RECORD_MARKER}\nno block here",
        block("{not json"),
    ],
    ids=["schema-2", "naive-time", "no-block", "not-json"],
)
def test_invalid_record_names_url(body: str) -> None:
    item = comment(body)
    with pytest.raises(RoundRecordError) as raised:
        parse_round_record(item)
    assert item.url in str(raised.value)


GOOD = render_round_record(sample_record())


def test_find_none() -> None:
    lookup = find_round_record([comment("hello")], PARTICIPANTS)
    assert (lookup.record, lookup.error, lookup.ignored_count) == (None, None, 0)
    assert lookup.comment is None


def test_find_one_by_operator() -> None:
    record_comment = comment(GOOD, n=2)
    lookup = find_round_record([comment("hi", n=1), record_comment], PARTICIPANTS)
    assert lookup.record == sample_record()
    assert lookup.error is None
    assert lookup.comment == record_comment


def test_find_login_differing_in_case() -> None:
    lookup = find_round_record([comment(GOOD, author="Operator-Login")], PARTICIPANTS)
    assert lookup.record == sample_record()


def test_find_two_by_operator() -> None:
    first, second = comment(GOOD, n=1), comment(GOOD, n=2)
    lookup = find_round_record([first, second], PARTICIPANTS)
    assert lookup.record is None
    assert lookup.error is not None
    assert first.url in str(lookup.error)
    assert second.url in str(lookup.error)
    assert lookup.comment is None


def test_find_unparsable_returns_error() -> None:
    unreadable = comment(block("{bad"))
    lookup = find_round_record([unreadable], PARTICIPANTS)
    assert lookup.record is None
    assert isinstance(lookup.error, RoundRecordError)
    assert lookup.comment == unreadable


def test_find_ignores_other_author() -> None:
    lookup = find_round_record([comment(GOOD, author="someone")], PARTICIPANTS)
    assert (lookup.record, lookup.error, lookup.ignored_count) == (None, None, 1)


def test_marker_below_first_line_is_not_a_record() -> None:
    lookup = find_round_record([comment(f"note\n{ROUND_RECORD_MARKER}")], PARTICIPANTS)
    assert (lookup.record, lookup.error, lookup.ignored_count) == (None, None, 0)


def test_a_record_with_the_earlier_marker_is_found() -> None:
    body = load_fixture("round-record-slice-102.md")
    assert body.startswith("<!-- agent-review:round-record -->")
    lookup = find_round_record([comment(body)], PARTICIPANTS)
    assert lookup.error is None
    assert lookup.record is not None
    assert len(lookup.record.rounds) == 2
    assert render_round_record(lookup.record).startswith(ROUND_RECORD_MARKER)


def test_render_uses_the_parsers_details_tag() -> None:
    assert DETAILS_TAG in render_round_record(sample_record())


HAND_OFF_REASON = "merge state BLOCKED <b>secret-reason</b>"


def outcome_of(result: OutcomeResult, decided_at: datetime = CREATED) -> Outcome:
    reason = HAND_OFF_REASON if result == OutcomeResult.HANDED_TO_PERSON else None
    return Outcome(result=result, head="bbb", reason=reason, decided_at=decided_at)


def record_with_outcome(outcome: Outcome) -> RoundRecord:
    return RoundRecord(
        schema_version=1,
        rounds=[
            Round(
                number=1,
                state=RoundState.FINISHED,
                head_before="aaa",
                head_after="bbb",
                started_at=CREATED,
                outcome=outcome,
            )
        ],
    )


@pytest.mark.parametrize("result", list(OutcomeResult))
def test_an_outcome_renders_and_parses_back_equal(result: OutcomeResult) -> None:
    record = record_with_outcome(outcome_of(result))
    body = render_round_record(record)
    assert parse_round_record(comment(body)) == record
    summary = body.split(DETAILS_TAG)[0]
    assert f"- Round 1 outcome: {result}" in summary
    assert "secret-reason" not in summary


def test_the_slice_102_record_parses_with_no_outcome() -> None:
    body = load_fixture("round-record-slice-102.md")
    record = parse_round_record(comment(body))
    assert len(record.rounds) == 2
    assert all(round_.outcome is None for round_ in record.rounds)


def test_a_hand_off_outcome_without_a_reason_is_a_record_error() -> None:
    bad = record_with_outcome(outcome_of(OutcomeResult.READY)).model_dump_json()
    bad = bad.replace('"result":"ready"', '"result":"handed_to_person"')
    with pytest.raises(RoundRecordError, match="needs a reason"):
        parse_round_record(comment(block(bad)))


def test_an_outcome_time_is_converted_to_utc() -> None:
    offset = datetime(2026, 11, 22, 14, 0, tzinfo=timezone(timedelta(hours=2)))
    outcome = outcome_of(OutcomeResult.READY, decided_at=offset)
    assert outcome.decided_at == CREATED
    assert outcome.decided_at.utcoffset() == timedelta(0)


def test_only_the_writers_record_counts_on_another_persons_pull_request() -> None:
    shared = Participants("github.com", "the-agent", "the-owner")
    of_the_owner = comment(GOOD, author="the-owner", n=1)
    of_the_writer = comment(GOOD, author="the-agent", n=2)

    lookup = find_round_record([of_the_owner, of_the_writer], shared)

    assert lookup.comment == of_the_writer
    assert (lookup.error, lookup.ignored_count) == (None, 1)
