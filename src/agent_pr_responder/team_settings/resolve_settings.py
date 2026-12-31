"""From a repository's settings to one pull request's (slice 110, D3). No I/O."""

from __future__ import annotations

from agent_pr_responder.config import (
    MergeOff,
    RepositoryConfig,
    SharedConfig,
    WorkerConfig,
)
from agent_pr_responder.errors import SettingsError
from agent_pr_responder.logins import DELETED_ACCOUNT
from agent_pr_responder.participants import Authored
from agent_pr_responder.person_instructions import PersonInstructions
from agent_pr_responder.settings_source import FixSettings, ListSettings, OffSettings
from agent_pr_responder.team_settings.team_file import (
    PEOPLE_KEY,
    PersonSettings,
    RespondMode,
    TeamFile,
)

# What applies where neither the person nor the team's `[defaults]` say.
UNSET_RESPOND = RespondMode.LIST
UNSET_MERGE = False


def check_team_file(service: SharedConfig, team: TeamFile) -> None:
    """Refuse a file that asks for what the service does not have for anyone.

    Raises:
        SettingsError: it turns on the own review, and the service has none.
    """
    if team.own_review and service.own_review is None:
        raise SettingsError(
            "own_review is true, but this instance has no own review to run"
        )


def resolve_settings(
    service: SharedConfig, team: TeamFile, pull_request: Authored
) -> OffSettings | ListSettings | FixSettings:
    """The settings of a pull request by who opened it.

    `team` has passed `check_team_file`.

    Raises:
        SettingsError: the author's model is not one the service offers. Others
            in the repository are not concerned.
    """
    login = pull_request.author_login
    if login is None:
        return OffSettings(f"opened by {DELETED_ACCOUNT}")
    named = team.people.get(login.lower())
    if named is None and pull_request.author_is_bot:
        # Dependency updates can arrive in bulk, so an app must be asked for.
        return OffSettings(f"opened by the app {login}, which {PEOPLE_KEY} lacks")
    person = _with_defaults(named or PersonSettings(), team.defaults)
    respond = UNSET_RESPOND if person.respond is None else person.respond
    if respond is RespondMode.OFF:
        return OffSettings(f'respond is "{respond}"')
    worker = _worker(service, person.model, login)
    instructions = None
    if person.instructions is not None and person.instructions.strip():
        instructions = PersonInstructions(login, person.instructions)
    if respond is RespondMode.LIST:
        return ListSettings(
            reviewers=tuple(team.reviewers),
            worker=worker,
            instructions=instructions,
            crashed_run_age_seconds=service.crashed_round_age_seconds,
        )
    merge = UNSET_MERGE if person.merge is None else person.merge
    return FixSettings(_repository(service, team, worker, merge), instructions)


def _with_defaults(person: PersonSettings, defaults: PersonSettings) -> PersonSettings:
    """Key by key, the person's value, or the team's default where it is not set."""
    return defaults.model_copy(update=person.model_dump(exclude_none=True))


def _worker(service: SharedConfig, name: str | None, login: str) -> WorkerConfig:
    chosen = service.default_model if name is None else name
    worker = service.models.get(chosen)
    if worker is None:
        raise SettingsError(
            f"the model {chosen!r} of {login} is not offered; this instance has "
            + ", ".join(service.models)
        )
    return worker


def _repository(
    service: SharedConfig, team: TeamFile, worker: WorkerConfig, merge: bool
) -> RepositoryConfig:
    """What a round reads: the team's rules within the service's limits."""
    if team.checks is None or team.round_limit is None:
        # `TeamFile` refuses `respond = "fix"` without them.
        raise ValueError("a settings file with a fix has its checks and round limit")
    return RepositoryConfig(
        reviewers=team.reviewers,
        round_limit=team.round_limit,
        checks=team.checks,
        command_timeout_seconds=service.command_timeout_seconds,
        crashed_round_age_seconds=service.crashed_round_age_seconds,
        worker=worker,
        setup=team.setup,
        own_review=service.own_review if team.own_review else None,
        request_review_from=team.request_review_from,
        request_review=team.request_review,
        # "none", not absent: whether to merge was decided for this author.
        merge_method=team.merge_method if merge else MergeOff.NONE,
    )
