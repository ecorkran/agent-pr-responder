"""The models of a repository's settings file (slice 110 design, D2)."""

from __future__ import annotations

from enum import StrEnum
from typing import Self, cast

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StrictBool,
    field_validator,
    model_validator,
)

from agent_pr_responder.config import Command
from agent_pr_responder.config.repository_config import MERGE_METHOD_KEY, check_login
from agent_pr_responder.host.port import MergeMethod
from agent_pr_responder.logins import without_bot_suffix

SETTINGS_PATH = ".github/agent-pr-responder.toml"
DEFAULTS_KEY = "defaults"
PEOPLE_KEY = "people"
MAX_INSTRUCTIONS_CHARACTERS = 4000


class RespondMode(StrEnum):
    """What happens to the reviews of a person's pull requests."""

    OFF = "off"
    LIST = "list"
    FIX = "fix"


class PersonSettings(BaseModel):
    """What a person can set. None is not set: the team's `[defaults]` decide."""

    model_config = ConfigDict(extra="forbid")

    respond: RespondMode | None = None
    merge: StrictBool | None = None
    # A name the service offers, not a provider's model.
    model: str | None = Field(default=None, min_length=1)
    # Empty is a value: it leaves out the team's default instructions.
    instructions: str | None = Field(
        default=None, max_length=MAX_INSTRUCTIONS_CHARACTERS
    )


class TeamFile(BaseModel):
    """The whole file. Logins are held without `[bot]`, and `people` lowercased."""

    model_config = ConfigDict(extra="forbid")

    reviewers: list[str]
    round_limit: int | None = Field(default=None, ge=1)
    checks: list[Command] | None = Field(default=None, min_length=1)
    setup: Command | None = None
    own_review: StrictBool = False
    request_review_from: str | None = None
    request_review: StrictBool | None = None
    # Without it nothing is merged in the repository, whoever asks.
    merge_method: MergeMethod | None = None
    defaults: PersonSettings = PersonSettings()
    people: dict[str, PersonSettings] = Field(default_factory=dict)

    @field_validator("reviewers")
    @classmethod
    def _read_reviewers(cls, reviewers: list[str]) -> list[str]:
        logins = [without_bot_suffix(login) for login in reviewers]
        for login in logins:
            check_login(login)
        return logins

    @field_validator("request_review_from")
    @classmethod
    def _check_requested_login(cls, login: str | None) -> str | None:
        if login is not None:
            check_login(login)
        return login

    @field_validator("people", mode="before")
    @classmethod
    def _check_people(cls, value: object) -> object:
        """Refuse two tables for one login, naming both as written."""
        if not isinstance(value, dict):
            raise ValueError(f"{PEOPLE_KEY} must be a table")
        table = cast(dict[object, object], value)
        written: dict[str, str] = {}
        for key in table:
            login = without_bot_suffix(str(key))
            check_login(login)
            earlier = written.setdefault(login.lower(), str(key))
            if earlier != str(key):
                raise ValueError(
                    f'{PEOPLE_KEY}."{earlier}" and {PEOPLE_KEY}."{key}" name the '
                    "same login"
                )
        return table

    @field_validator("people")
    @classmethod
    def _key_people(
        cls, people: dict[str, PersonSettings]
    ) -> dict[str, PersonSettings]:
        return {
            without_bot_suffix(login).lower(): settings
            for login, settings in people.items()
        }

    @model_validator(mode="after")
    def _check_what_is_needed(self) -> Self:
        """Every setting has what it needs to work, wherever it is set."""
        tables = {DEFAULTS_KEY: self.defaults} | {
            f"{PEOPLE_KEY}.{login}": settings for login, settings in self.people.items()
        }
        problems: list[str] = []
        fixing = [k for k, table in tables.items() if table.respond is RespondMode.FIX]
        if fixing:
            needed = {"checks": self.checks, "round_limit": self.round_limit}
            problems += [
                f'{key} is needed, because {fixing[0]}.respond is "fix"'
                for key, value in needed.items()
                if value is None
            ]
        if self.merge_method is None:
            problems += [
                f"{key}.merge is true, but {MERGE_METHOD_KEY} is not set, so nothing "
                "would be merged"
                for key, table in tables.items()
                if table.merge
            ]
        if self.request_review and self.request_review_from is None:
            problems.append("request_review = true needs request_review_from")
        if problems:
            raise ValueError("; ".join(problems))
        return self


def team_merge_hint(repository: str) -> str:
    """How a team has its passing pull requests merged."""
    values = ", ".join(f'"{method}"' for method in MergeMethod)
    return (
        f"to merge passing pull requests of {repository}, set {MERGE_METHOD_KEY} "
        f"(one of {values}) in its {SETTINGS_PATH}, and merge = true for whoever "
        "wants it"
    )
