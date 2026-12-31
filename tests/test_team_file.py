"""One repository's settings file (slice 110 design, D2)."""

from __future__ import annotations

import pytest

from agent_pr_responder.errors import SettingsError
from agent_pr_responder.host.port import MergeMethod
from agent_pr_responder.team_settings import (
    PersonSettings,
    RespondMode,
    TeamFile,
    parse_team_file,
)

REVIEWERS = 'reviewers = ["reviewer"]\n'
FIX_NEEDS = 'round_limit = 2\nchecks = [["make", "check"]]\n'

# The example under API Contracts, with values.
EXAMPLE = """\
reviewers = ["example-reviewer[bot]"]
round_limit = 2
checks = [["make", "check"]]
setup = ["make", "deps"]
own_review = true
request_review_from = "example-reviewer"
merge_method = "squash"

[defaults]
respond = "list"
merge = false

[people."Example-Login"]
respond = "fix"
merge = true
model = "strong"
instructions = \"\"\"
Write a test first.
\"\"\"
"""


def test_the_example_of_the_design() -> None:
    assert parse_team_file(EXAMPLE) == TeamFile(
        reviewers=["example-reviewer"],
        round_limit=2,
        checks=[["make", "check"]],
        setup=["make", "deps"],
        own_review=True,
        request_review_from="example-reviewer",
        merge_method=MergeMethod.SQUASH,
        defaults=PersonSettings(respond=RespondMode.LIST, merge=False),
        people={
            "example-login": PersonSettings(
                respond=RespondMode.FIX,
                merge=True,
                model="strong",
                instructions="Write a test first.\n",
            )
        },
    )


@pytest.mark.parametrize(
    "text",
    [
        REVIEWERS,
        "reviewers = []\n",
        REVIEWERS + 'merge_method = "merge"\n',
        REVIEWERS + FIX_NEEDS,
        REVIEWERS + f'[defaults]\ninstructions = "{"x" * 4000}"\n',
        REVIEWERS + '[people.alice]\nmodel = "strong"\n',
        REVIEWERS + '[people."name[bot]"]\nrespond = "list"\n',
    ],
    ids=["reviewers", "none", "method", "checks", "4000", "model", "bot"],
)
def test_valid_files(text: str) -> None:
    parse_team_file(text)


def test_logins_are_read_without_bot_and_people_without_case() -> None:
    team = parse_team_file(
        'reviewers = ["name[bot]", "Other"]\n'
        '[people."Helper[bot]"]\nrespond = "off"\n[people.Alice]\nmerge = false\n'
    )
    assert team.reviewers == ["name", "Other"]
    assert set(team.people) == {"helper", "alice"}


ERRORS = [
    ("not TOML", "reviewers = [", "is not valid TOML"),
    ("empty", "", "reviewers: Field required"),
    ("no login", 'reviewers = ["[bot]"]\n', "reviewers"),
    ("space in a login", 'reviewers = ["a b"]\n', "reviewers"),
    ("unknown key", REVIEWERS + "model = 1\n", "model"),
    ("unknown person's key", REVIEWERS + "[people.a]\nfix = true\n", "people.a.fix"),
    (
        "wrong mode",
        REVIEWERS + '[defaults]\nrespond = "lst"\n',
        "defaults.respond: Input should be 'off', 'list' or 'fix'",
    ),
    ("text for yes", REVIEWERS + '[people.a]\nmerge = "yes"\n', "people.a.merge"),
    ("wrong method", REVIEWERS + 'merge_method = "none"\n', "merge_method"),
    (
        "fix without checks",
        REVIEWERS + 'round_limit = 2\n[people.a]\nrespond = "fix"\n',
        'checks is needed, because people.a.respond is "fix"',
    ),
    (
        "fix without a limit",
        REVIEWERS + 'checks = [["true"]]\n[defaults]\nrespond = "fix"\n',
        'round_limit is needed, because defaults.respond is "fix"',
    ),
    (
        "merging without a method",
        REVIEWERS + "[people.a]\nmerge = true\n",
        "people.a.merge is true, but merge_method is not set",
    ),
    (
        "merging by default without a method",
        REVIEWERS + "[defaults]\nmerge = true\n",
        "defaults.merge is true, but merge_method is not set",
    ),
    (
        "two letter cases",
        REVIEWERS + "[people.Alice]\n[people.alice]\n",
        'people."Alice" and people."alice" name the same login',
    ),
    (
        "with and without bot",
        REVIEWERS + '[people."name[bot]"]\n[people.name]\n',
        'people."name[bot]" and people."name" name the same login',
    ),
    (
        "long instructions",
        REVIEWERS + f'[people.a]\ninstructions = "{"x" * 4001}"\n',
        "people.a.instructions: String should have at most 4000 characters",
    ),
    ("no name for a model", REVIEWERS + '[defaults]\nmodel = ""\n', "defaults.model"),
    (
        "request without a name",
        REVIEWERS + "request_review = true\n",
        "request_review = true needs request_review_from",
    ),
    ("people as a list", REVIEWERS + "people = []\n", "people must be a table"),
]


@pytest.mark.parametrize(
    ("text", "message"),
    [(text, message) for _, text, message in ERRORS],
    ids=[name for name, _, _ in ERRORS],
)
def test_a_wrong_file_names_its_key(text: str, message: str) -> None:
    with pytest.raises(SettingsError) as caught:
        parse_team_file(text)
    assert message in str(caught.value)


def test_every_wrong_key_is_named() -> None:
    with pytest.raises(SettingsError) as caught:
        parse_team_file('round_limit = 0\n[defaults]\nrespond = "lst"\n')
    for key in ("reviewers", "round_limit", "defaults.respond"):
        assert f"{key}: " in str(caught.value)
