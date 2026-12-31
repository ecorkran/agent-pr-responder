"""Whole polls of a shared instance, over local repositories (slice 110, D3 to D9)."""

from __future__ import annotations

import logging
from dataclasses import replace
from pathlib import Path

import pytest

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.app_token import TokenPurpose
from agent_pr_responder.host.port import ThreadComment
from agent_pr_responder.repository_access import RepositoryAccess
from agent_pr_responder.round_record import RoundState
from agent_pr_responder.target import RepositoryRef
from agent_pr_responder.work_limit import STARTS_FILE
from tests.support.findings import CREATED_AT
from tests.support.host_setup import (
    add_review,
    answer_threads,
    seed_record,
)
from tests.support.recording_host import HostMethod
from tests.support.round_helpers import NOW
from tests.support.run_stage import recorded_round
from tests.support.shared_text import SHARED_REPOSITORY
from tests.support.shared_watch import (
    FIX_KEYS,
    FIX_TEXT,
    due,
    pushed,
    rounds_of,
    shared_stage,
)

OTHER = "github.com/owner/other"


def test_two_authors_in_one_repository_get_what_each_chose(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path, FIX_TEXT + '[people.bob]\nrespond = "off"\n')
    fixed, off = due(stage), stage.open(2, "bob")
    add_review(off)

    assert not stage.watcher().poll().failed

    assert rounds_of(fixed) == [RoundState.FINISHED] and pushed(stage, 1)
    assert off.calls == [] and not pushed(stage, 2)


def test_instructions_and_models_reach_only_their_own_author(tmp_path: Path) -> None:
    people = (
        '[people.alice]\nmodel = "strong"\ninstructions = "alice: tests first"\n'
        '[people.bob]\ninstructions = "bob: be brief"\n'
    )
    stage = shared_stage(tmp_path, FIX_TEXT + people)
    due(stage, 1, "alice")
    due(stage, 2, "bob")

    assert not stage.watcher().poll().failed

    first, second = stage.worker.prompts
    assert "alice: tests first" in first and "bob" not in first
    assert "bob: be brief" in second and "alice" not in second
    assert stage.worker.models == ["claude-opus-5-6", "claude-sonnet-5-5"]


def test_a_model_that_is_not_offered_fails_its_author_only(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage = shared_stage(tmp_path, FIX_TEXT + '[people.bob]\nmodel = "huge"\n')
    wrong = stage.open(1, "bob")
    right = due(stage, 2, "alice")
    assert stage.watcher().poll().failed
    assert wrong.calls == [] and rounds_of(right) == [RoundState.FINISHED]
    assert "the model 'huge' of bob is not offered" in caplog.text


def test_the_daily_limit_is_each_repositorys(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path)
    stage.configure({SHARED_REPOSITORY: 1, OTHER: 1})
    stage.set_team_file(FIX_TEXT, OTHER)
    first, waiting = due(stage, 1), due(stage, 2, "bob")
    # The script answers in the order the jobs run, so the waiting one is last.
    second_step = stage.worker.steps.pop()
    other = due(stage, 3, repository="other")
    stage.worker.steps.append(second_step)

    assert not stage.watcher().poll().failed

    assert rounds_of(first) == rounds_of(other) == [RoundState.FINISHED]
    assert rounds_of(waiting) == []
    said = "no round (for bob): the daily limit of 1 jobs for the repository is reached"
    assert any(said in line for line in stage.lines)

    # A restart keeps the count, and a day later the work goes on.
    stage.watcher().poll()
    assert rounds_of(waiting) == []
    stage.clock.advance(24 * 60 * 60)
    stage.watcher().poll()
    assert rounds_of(waiting) == [RoundState.FINISHED]


def test_a_broken_count_stops_jobs_and_nothing_else(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    stage = shared_stage(tmp_path)
    waiting, crashed = due(stage, 1), stage.open(2)
    started = NOW.replace(hour=1)
    seed_record(crashed, recorded_round(1, RoundState.STARTED, started_at=started))
    stage.local.paths.state_dir.mkdir()
    (stage.local.paths.state_dir / STARTS_FILE).write_text("[", encoding="utf-8")

    assert stage.watcher().poll().failed

    assert waiting.writes() == [] and stage.worker.prompts == []
    assert rounds_of(crashed) == [RoundState.HANDED_TO_PERSON]
    assert STARTS_FILE in caplog.text


def test_a_changed_file_applies_from_the_next_poll(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path, FIX_TEXT.replace('"fix"', '"off"'))
    host = due(stage)
    watcher = stage.watcher()
    watcher.poll()
    assert host.calls == []
    stage.set_team_file(FIX_TEXT)
    watcher.poll()
    # The review from before the change is answered.
    assert rounds_of(host) == [RoundState.FINISHED]


def test_a_crashed_round_stays_while_its_author_is_off(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path, FIX_TEXT.replace('"fix"', '"off"'))
    host = stage.open()
    seed_record(host, recorded_round(1, RoundState.STARTED))
    stage.clock.advance(24 * 60 * 60)
    stage.watcher().poll()
    assert rounds_of(host) == [RoundState.STARTED]


def test_a_person_named_as_the_app_does_not_write_its_record(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path)
    host = due(stage)
    host.writes_as_app = False
    seed_record(host, recorded_round(1, RoundState.HANDED_TO_PERSON))
    host.writes_as_app = True
    stage.watcher().poll()
    # The forged record would have ended the loop.
    assert rounds_of(host) == [RoundState.FINISHED]
    assert len(host.comments) == 2


def test_the_owners_last_word_answers_a_thread_and_a_strangers_does_not(
    tmp_path: Path,
) -> None:
    stage = shared_stage(tmp_path)
    host = due(stage)
    answer_threads(host, stage.worker, {"T9": "rejected"})
    stage.worker.steps.pop()

    def reply(index: int, author: str) -> None:
        thread = host.threads[index]
        said = ThreadComment(author, f"word of {author}", CREATED_AT, "url")
        host.threads[index] = replace(thread, comments=(*thread.comments, said))

    reply(0, "stranger")
    reply(1, "alice")

    assert not stage.watcher().poll().failed

    (prompt,) = stage.worker.prompts
    assert "Thread id: T1" in prompt and "T9" not in prompt
    assert "word of stranger" not in prompt


@pytest.mark.parametrize("what", ["listing", "token", "file"])
def test_one_repositorys_failure_does_not_stop_the_next(
    tmp_path: Path,
    what: str,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    caplog.set_level(logging.ERROR)
    stage = shared_stage(tmp_path)
    stage.configure({SHARED_REPOSITORY: 5, OTHER: 5})
    stage.set_team_file(FIX_TEXT, OTHER)
    first = stage.open()
    second = due(stage, 2, repository="other")
    if what == "listing":
        error = HostError("HTTP 502")
        stage.hosts.fail(HostMethod.READ_REPOSITORY_PULL_REQUESTS, error)
    elif what == "file":
        stage.set_team_file("reviewers = [")
    else:
        real = stage.access

        def access(ref: RepositoryRef, purpose: TokenPurpose) -> RepositoryAccess:
            if ref.repository == "name":
                raise HostError("the app is not installed there")
            return real(ref, purpose)

        monkeypatch.setattr(stage, "access", access)

    assert stage.watcher().poll().failed

    assert first.calls == []
    assert rounds_of(second) == [RoundState.FINISHED]
    assert f"{SHARED_REPOSITORY}: " in caplog.text


def test_a_team_without_checks_cannot_turn_fixing_on(tmp_path: Path) -> None:
    stage = shared_stage(tmp_path, FIX_TEXT.replace(FIX_KEYS, ""))
    host = due(stage)
    assert stage.watcher().poll().failed
    assert host.calls == [] and "checks is needed" in stage.lines[0]
