"""The measure: classifying one record, and counting over the host (D8, D9)."""

from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.config import MERGE_METHOD_KEY
from agent_pr_responder.errors import HostError, RoundRecordError
from agent_pr_responder.host.port import PullRequestComment, PullRequestState
from agent_pr_responder.measure import (
    Ending,
    Measure,
    classify_ending,
    collect_measure,
    latest_hand_off_reason,
)
from agent_pr_responder.round import CRASHED_ROUND_REASON
from agent_pr_responder.round_record import (
    ROUND_RECORD_MARKER,
    SCHEMA_VERSION,
    OutcomeResult,
    Round,
    RoundRecord,
    RoundState,
)
from tests.support.end_rounds import finished_round
from tests.support.findings import CREATED_AT
from tests.support.host_setup import seed_record
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.round_helpers import NOW
from tests.support.watch_stage import WatchStage, watch_stage
from tests.support.workspace_setup import REF

OPEN = PullRequestState.OPEN
CLOSED = PullRequestState.CLOSED
MERGED = PullRequestState.MERGED


def record(*rounds: Round) -> RoundRecord:
    return RoundRecord(schema_version=SCHEMA_VERSION, rounds=list(rounds))


def handed_round(number: int, reason: str | None = "needs a person") -> Round:
    return Round(
        number=number,
        state=RoundState.HANDED_TO_PERSON,
        head_before="h",
        reason=reason,
        started_at=NOW,
    )


def started_round(number: int) -> Round:
    return Round(
        number=number, state=RoundState.STARTED, head_before="h", started_at=NOW
    )


def ended(result: OutcomeResult, number: int = 1) -> Round:
    return finished_round(number, result=result)


@pytest.mark.parametrize(
    ("rounds", "state", "expected"),
    [
        # Rule 1: a hand-off stays counted when the pull request passed later.
        (
            [handed_round(1), ended(OutcomeResult.MERGED, 2)],
            MERGED,
            Ending.HANDED_TO_PERSON,
        ),
        (
            [finished_round(1), ended(OutcomeResult.HANDED_TO_PERSON, 2)],
            OPEN,
            Ending.HANDED_TO_PERSON,
        ),
        (
            [ended(OutcomeResult.HANDED_TO_PERSON, 1), ended(OutcomeResult.READY, 2)],
            OPEN,
            Ending.HANDED_TO_PERSON,
        ),
        ([started_round(1)], CLOSED, Ending.HANDED_TO_PERSON),
        ([started_round(1)], MERGED, Ending.HANDED_TO_PERSON),
        # Rule 2.
        ([finished_round(1), ended(OutcomeResult.READY, 2)], OPEN, Ending.READY),
        # Rule 3.
        ([ended(OutcomeResult.MERGED)], MERGED, Ending.MERGED),
        ([ended(OutcomeResult.MERGING)], MERGED, Ending.MERGED),
        # `merging` anywhere else is no outcome.
        ([ended(OutcomeResult.MERGING)], OPEN, Ending.IN_LOOP),
        ([ended(OutcomeResult.MERGING)], CLOSED, Ending.ENDED_OUTSIDE),
        # Rule 4.
        ([finished_round(1)], MERGED, Ending.ENDED_OUTSIDE),
        ([finished_round(1)], CLOSED, Ending.ENDED_OUTSIDE),
        # Rule 5.
        ([started_round(1)], OPEN, Ending.IN_LOOP),
        ([finished_round(1)], OPEN, Ending.IN_LOOP),
    ],
    ids=[
        "handed-then-merged",
        "outcome-handed",
        "first-outcome-handed-then-ready",
        "started-closed",
        "started-merged",
        "ready",
        "merged",
        "merging-on-merged",
        "merging-on-open",
        "merging-on-closed",
        "no-outcome-merged",
        "no-outcome-closed",
        "started-open",
        "finished-open",
    ],
)
def test_classify_ending(
    rounds: list[Round], state: PullRequestState, expected: Ending
) -> None:
    assert classify_ending(record(*rounds), state) is expected


def test_the_latest_hand_off_reason_comes_from_a_round_or_an_outcome() -> None:
    by_round = record(handed_round(1, "first"), handed_round(2, "second"))
    assert latest_hand_off_reason(by_round, OPEN) == "second"
    by_outcome = record(
        handed_round(1, "first"), ended(OutcomeResult.HANDED_TO_PERSON, 2)
    )
    assert latest_hand_off_reason(by_outcome, OPEN) == "a reason"


def test_a_crashed_last_round_on_a_closed_pull_request_gives_the_crash_reason() -> None:
    crashed = record(handed_round(1), started_round(2))
    assert latest_hand_off_reason(crashed, CLOSED) == CRASHED_ROUND_REASON


def test_a_hand_off_with_no_reason_is_an_error_not_a_placeholder() -> None:
    with pytest.raises(RoundRecordError, match="round 1 .* no reason"):
        latest_hand_off_reason(record(handed_round(1, None)), OPEN)


def test_the_share_counts_handed_and_ended_outside_but_not_ready() -> None:
    measure = Measure(1, 5, 2, 1, 1, (), (), ())
    assert measure.reviewed == 10
    assert measure.share == 0.2


def test_nothing_reviewed_has_no_share() -> None:
    assert Measure(0, 0, 0, 0, 0, (), (), ()).share is None


# collect_measure over the recording hosts

OTHER_KEY = f"{REF.host}/{REF.owner}/other"
SAME_KEY = f"{REF.host}/{REF.owner}/{REF.repository}"


def stage_of_two(
    tmp_path: Path, *, merge_in: tuple[str, ...] = (), value: str = "squash"
) -> WatchStage:
    stage = watch_stage(tmp_path, SAME_KEY, OTHER_KEY)
    text = stage.config.read_text(encoding="utf-8")
    for key in merge_in:
        header = f'[repositories."{key}"]\n'
        merging = f'{MERGE_METHOD_KEY} = "{value}"\n'
        text = text.replace(header, header + merging, 1)
    stage.config.write_text(text, encoding="utf-8")
    return stage


def add(stage: WatchStage, number: int, *, other: bool = False) -> RecordingHost:
    ref = replace(REF, number=number, repository="other" if other else REF.repository)
    return stage.hosts.add(ref)


def test_counts_the_listing_of_each_repository(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path)
    handed = add(stage, 1)
    seed_record(handed, handed_round(1, "needs a person"))
    ready = add(stage, 2, other=True)
    seed_record(ready, ended(OutcomeResult.READY))
    add(stage, 3)  # no record: left out
    in_loop = add(stage, 4, other=True)
    seed_record(in_loop, started_round(1))
    measure = collect_measure(stage.config, stage.hosts)
    assert (measure.handed_to_person, measure.ready, measure.in_loop) == (1, 1, 1)
    assert measure.reviewed == 3
    assert measure.share == pytest.approx(1 / 3)
    assert measure.handed == ((handed.pull_request.url, "needs a person"),)
    assert measure.unreadable == ()


def test_an_unreadable_record_is_apart_from_every_count(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path)
    broken = add(stage, 1)
    broken.comments.append(
        PullRequestComment(
            "IC_bad",
            broken.operator.login,
            ROUND_RECORD_MARKER,
            CREATED_AT,
            f"{broken.pull_request.url}#issuecomment-bad",
        )
    )
    fine = add(stage, 2)
    seed_record(fine, handed_round(1))
    measure = collect_measure(stage.config, stage.hosts)
    assert measure.reviewed == 1
    ((url, error),) = measure.unreadable
    assert url == broken.pull_request.url
    assert "no fenced block" in str(error)


def test_a_hand_off_with_no_reason_counts_as_handed_and_is_listed_apart(
    tmp_path: Path,
) -> None:
    stage = stage_of_two(tmp_path)
    reasonless = add(stage, 1)
    seed_record(reasonless, handed_round(1, None))
    fine = add(stage, 2)
    seed_record(fine, handed_round(1))
    measure = collect_measure(stage.config, stage.hosts)
    assert (measure.handed_to_person, measure.reviewed) == (2, 2)
    assert measure.handed == ((fine.pull_request.url, "needs a person"),)
    ((url, error),) = measure.unreadable
    assert url == reasonless.pull_request.url
    assert "no reason" in str(error)


def test_a_failed_listing_is_raised(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path)
    stage.hosts.fail(HostMethod.LIST_PULL_REQUESTS, HostError("the search failed"))
    with pytest.raises(HostError, match="the search failed"):
        collect_measure(stage.config, stage.hosts)


def test_a_failed_read_of_comments_is_raised(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path)
    host = add(stage, 1)
    host.fail(HostMethod.READ_COMMENTS, HostError("the read failed"))
    with pytest.raises(HostError, match="the read failed"):
        collect_measure(stage.config, stage.hosts)


def test_the_operator_is_identified_once_for_each_host(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path)
    collect_measure(stage.config, stage.hosts)
    identified = [
        c for c in stage.hosts.calls if c.method is HostMethod.IDENTIFY_OPERATOR
    ]
    listed = [c for c in stage.hosts.calls if c.method is HostMethod.LIST_PULL_REQUESTS]
    assert len(identified) == 1
    assert [c.arguments[:3] for c in listed] == [
        (REF.host, REF.owner, REF.repository),
        (REF.host, REF.owner, "other"),
    ]


def test_sections_without_merge_method(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path, merge_in=(OTHER_KEY,))
    assert collect_measure(stage.config, stage.hosts).sections_without_merge == (
        SAME_KEY,
    )


def test_every_section_with_merge_method_leaves_the_list_empty(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path, merge_in=(SAME_KEY, OTHER_KEY))
    assert collect_measure(stage.config, stage.hosts).sections_without_merge == ()


def test_a_section_set_to_none_is_not_listed(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path, merge_in=(OTHER_KEY,), value="none")
    assert collect_measure(stage.config, stage.hosts).sections_without_merge == (
        SAME_KEY,
    )


def test_a_top_level_merge_method_leaves_the_list_empty(tmp_path: Path) -> None:
    stage = stage_of_two(tmp_path)
    text = stage.config.read_text(encoding="utf-8")
    stage.config.write_text(f'{MERGE_METHOD_KEY} = "squash"\n{text}', encoding="utf-8")
    assert collect_measure(stage.config, stage.hosts).sections_without_merge == ()
