"""From the service's file and the team's to one pull request (slice 110, D3)."""

from __future__ import annotations

from dataclasses import dataclass

import pytest

from agent_pr_responder.config import (
    MergeOff,
    RepositoryConfig,
    SharedConfig,
    WorkerConfig,
)
from agent_pr_responder.errors import SettingsError
from agent_pr_responder.host.port import MergeMethod
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.settings_source import FixSettings, ListSettings, OffSettings
from agent_pr_responder.team_settings import (
    check_team_file,
    parse_team_file,
    resolve_settings,
)

STANDARD = WorkerConfig(profile="sdk", model="standard-model", timeout_seconds=600)
STRONG = WorkerConfig(profile="sdk", model="strong-model", timeout_seconds=900)
SERVICE = SharedConfig.model_validate(
    {
        "default_model": "standard",
        "model_env": [],
        "command_timeout_seconds": 60,
        "crashed_round_age_seconds": 14400,
        "own_review": ["review", "{worktree}"],
        "models": {"standard": STANDARD, "strong": STRONG},
        "repositories": {"github.com/owner/name": {"daily_jobs": 1}},
    }
)
MINIMAL = 'reviewers = ["reviewer"]\n'
FIXING = (
    MINIMAL
    + 'round_limit = 3\nchecks = [["make", "check"]]\nmerge_method = "squash"\n'
    + '[defaults]\nrespond = "fix"\nmerge = true\n'
)


@dataclass(frozen=True)
class Opened:
    """Who opened a pull request."""

    author_login: str | None = "alice"
    author_is_bot: bool = False


def resolve(
    text: str, opened: Opened | None = None
) -> OffSettings | ListSettings | FixSettings:
    return resolve_settings(SERVICE, parse_team_file(text), opened or Opened())


def fix(text: str, opened: Opened | None = None) -> FixSettings:
    settings = resolve(text, opened)
    assert isinstance(settings, FixSettings)
    return settings


def test_a_file_with_reviewers_only_lists_for_everyone() -> None:
    assert resolve(MINIMAL) == ListSettings(("reviewer",), STANDARD, None, 14400)


def test_a_round_reads_the_teams_rules_within_the_services_limits() -> None:
    text = (
        'reviewers = ["reviewer[bot]"]\nround_limit = 3\n'
        'checks = [["make", "check"]]\nsetup = ["make", "deps"]\nown_review = true\n'
        'request_review_from = "reader"\nrequest_review = true\n'
        '[defaults]\nrespond = "fix"\nmodel = "strong"\ninstructions = "Be brief."\n'
    )
    assert fix(text) == FixSettings(
        RepositoryConfig(
            reviewers=["reviewer"],
            round_limit=3,
            checks=[["make", "check"]],
            command_timeout_seconds=60,
            crashed_round_age_seconds=14400,
            worker=STRONG,
            setup=["make", "deps"],
            own_review=["review", "{worktree}"],
            request_review_from="reader",
            request_review=True,
            merge_method=MergeOff.NONE,
        ),
        PersonInstructions("alice", "Be brief."),
    )


def test_the_own_review_is_off_unless_the_team_turns_it_on() -> None:
    assert fix(FIXING).repository.own_review is None


def test_merging_is_the_teams_method_where_it_is_on_for_the_author() -> None:
    text = FIXING + "[people.bob]\nmerge = false\n"
    assert fix(text).repository.merge_by is MergeMethod.SQUASH
    assert fix(text, Opened("bob")).repository.merge_by is None


def test_a_persons_value_wins_key_by_key() -> None:
    text = FIXING + '[people.Alice]\nmodel = "strong"\n'
    settings = fix(text, Opened("aLICE"))
    assert settings.repository.worker == STRONG
    assert settings.repository.merge_by is MergeMethod.SQUASH
    assert fix(text, Opened("bob")).repository.worker == STANDARD


def test_empty_instructions_leave_out_the_teams() -> None:
    text = FIXING + 'instructions = "Team."\n[people.alice]\ninstructions = ""\n'
    assert fix(text).instructions is None
    assert fix(text, Opened("bob")).instructions == PersonInstructions("bob", "Team.")


@pytest.mark.parametrize("mode", ["list", "fix"])
def test_a_model_that_is_not_offered_fails_its_author_only(mode: str) -> None:
    text = FIXING + f'[people.alice]\nrespond = "{mode}"\nmodel = "huge"\n'
    with pytest.raises(SettingsError, match="'huge' of alice.*standard, strong"):
        resolve(text)
    assert isinstance(resolve(text, Opened("bob")), FixSettings)


def test_a_model_does_not_matter_where_nothing_is_done() -> None:
    text = MINIMAL + '[people.alice]\nrespond = "off"\nmodel = "huge"\n'
    assert resolve(text) == OffSettings('respond is "off"')


@pytest.mark.parametrize("text", [MINIMAL, FIXING])
def test_an_app_is_off_unless_it_is_named(text: str) -> None:
    helper = Opened("helper", author_is_bot=True)
    assert resolve(text, helper) == OffSettings(
        "opened by the app helper, which people lacks"
    )
    named = text + '[people."Helper[bot]"]\nrespond = "list"\n'
    assert isinstance(resolve(named, helper), ListSettings)


def test_a_deleted_account_is_off() -> None:
    assert resolve(FIXING, Opened(None)) == OffSettings("opened by a deleted account")


def test_an_own_review_the_service_lacks_fails_the_repository() -> None:
    team = parse_team_file("own_review = true\n" + MINIMAL)
    check_team_file(SERVICE, team)
    without = SERVICE.model_copy(update={"own_review": None})
    with pytest.raises(SettingsError, match="own_review is true"):
        check_team_file(without, team)
