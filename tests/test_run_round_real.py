"""`run_round` for real: full rounds and review requests."""

from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.round_record import RoundState, Verdict
from tests.support.git_repos import git
from tests.support.hand_off_stage import (
    SECOND_READER,
    handed_off,
    stage_with_findings,
)
from tests.support.recording_host import HostMethod
from tests.support.round_helpers import branch_head
from tests.support.run_stage import (
    REVIEW_ID,
)

READS = [
    HostMethod.IDENTIFY_OPERATOR,
    HostMethod.READ_PULL_REQUEST,
    HostMethod.READ_COMMENTS,
    HostMethod.READ_REVIEWS,
    HostMethod.READ_REVIEW_THREADS,
]


def test_full_round_calls_the_host_in_order(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, SECOND_READER, T1="fixed", T2="rejected")
    run = stage.run()
    assert run.failure is None
    assert stage.host.methods() == [
        *READS,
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
    (written,) = stage.rounds()
    assert run.written is not None and written == run.written.round
    assert written.state is RoundState.FINISHED
    assert written.head_after == branch_head(stage.local)
    assert written.verdicts == {"T1": Verdict.FIXED, "T2": Verdict.REJECTED}
    assert written.review_id == REVIEW_ID
    assert stage.host.review_requests == ["second-reader"]


def test_second_round_updates_the_same_comment(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, SECOND_READER)
    stage.run()
    pushed = branch_head(stage.local)
    local = stage.local
    git(local.origin, "update-ref", "refs/pull/1/head", pushed, env=local.env)
    stage.host.pull_request = replace(stage.host.pull_request, head_sha=pushed)
    stage.review("PRR_2")
    stage.answers(T2="rejected")
    run = stage.run()
    assert run.failure is None
    assert stage.host.methods().count(HostMethod.CREATE_COMMENT) == 1
    assert len(stage.host.comments) == 1
    first, second = stage.rounds()
    assert (first.number, second.number) == (1, 2)
    assert (second.state, second.review_id) == (RoundState.FINISHED, "PRR_2")
    assert second.head_before == pushed
    assert run.written is not None and second == run.written.round


def test_needs_person_is_not_a_failure(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, T1="needs_person")
    run = stage.run()
    assert run.failure is None
    assert handed_off(stage).reason == "1 of 1 finding needs a person"


def test_rules_decide_against_a_copilot_request(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, 'request_review_from = "@copilot"\n')
    stage.host.brings_review = True
    run = stage.run()
    assert run.failure is None
    assert stage.host.methods().count(HostMethod.PUSHES_BRING_REVIEW) == 1
    assert stage.host.review_requests == []


def test_other_reviewer_is_requested_without_reading_rules(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, SECOND_READER)
    stage.run()
    assert HostMethod.PUSHES_BRING_REVIEW not in stage.host.methods()
    assert stage.host.review_requests == ["second-reader"]


def test_no_change_all_rejected_requests_nothing(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, SECOND_READER, T1="rejected")
    run = stage.run()
    assert run.failure is None
    assert branch_head(stage.local) == stage.local.head
    assert stage.host.review_requests == []


@pytest.mark.parametrize("dry_run", [False, True])
def test_an_old_gh_stops_a_copilot_round_before_it_starts(
    tmp_path: Path, dry_run: bool
) -> None:
    stage = stage_with_findings(tmp_path, 'request_review_from = "@copilot"\n')
    stage.host.fail(HostMethod.CHECK_CAN_REQUEST_COPILOT, HostError("gh is too old"))
    with pytest.raises(HostError, match="too old"):
        stage.run(dry_run=dry_run)
    assert stage.host.writes() == []
    assert stage.worker.prompts == []


def test_gh_is_not_checked_for_another_reviewer(tmp_path: Path) -> None:
    stage = stage_with_findings(tmp_path, SECOND_READER)
    stage.run()
    assert HostMethod.CHECK_CAN_REQUEST_COPILOT not in stage.host.methods()
