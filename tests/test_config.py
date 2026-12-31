from pathlib import Path

import pytest

from agent_pr_responder.config import (
    MERGE_METHOD_KEY,
    RepositoryConfig,
    WatchConfig,
    WorkerConfig,
    load_config,
    lookup_repository,
    merge_method_hint,
    repository_key,
    require_watch,
)
from agent_pr_responder.config.merge_off import MergeOff
from agent_pr_responder.errors import ConfigError, RepositoryNotConfiguredError
from agent_pr_responder.host.port import MergeMethod
from agent_pr_responder.target import PullRequestRef
from tests.support.config_text import REQUIRED_KEYS, section, watch_table

FULL_SECTION = """
[repositories."github.com/cli/cli"]
reviewers = ["copilot-pull-request-reviewer"]
round_limit = 2
setup = ["uv", "sync"]
checks = [["uv", "run", "pytest"], ["uv", "run", "ruff", "check"]]
own_review = ["sq", "review", "code", "--cwd", "{worktree}", "--diff", \
"{head}..{change}", "--no-save", "--profile", "sdk", "--model", "claude-sonnet-5-5"]
command_timeout_seconds = 1800
crashed_round_age_seconds = 14400

[repositories."github.com/cli/cli".worker]
profile = "sdk"
model = "claude-sonnet-5-5"
timeout_seconds = 3600
"""

VALID = FULL_SECTION + "\n" + section("GitHub.com/Astral-SH/uv", '["a", "b"]')


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "config.toml"
    path.write_text(text, encoding="utf-8")
    return path


def test_valid_file_loads_with_lowercased_keys(tmp_path: Path) -> None:
    config = load_config(write(tmp_path, VALID))
    assert set(config.personal_repositories()) == {
        "github.com/cli/cli",
        "github.com/astral-sh/uv",
    }
    assert config.personal_repositories()["github.com/astral-sh/uv"].reviewers == [
        "a",
        "b",
    ]


def test_lookup_ignores_case(tmp_path: Path) -> None:
    path = write(tmp_path, VALID)
    config = load_config(path)
    ref = PullRequestRef("github.com", "CLI", "Cli", 1)
    assert lookup_repository(config, ref, path).reviewers == [
        "copilot-pull-request-reviewer"
    ]


def test_lookup_refuses_unconfigured_repository(tmp_path: Path) -> None:
    path = write(tmp_path, VALID)
    config = load_config(path)
    ref = PullRequestRef("github.com", "octo", "hello", 1)
    with pytest.raises(RepositoryNotConfiguredError) as raised:
        lookup_repository(config, ref, path)
    assert str(path) in str(raised.value)
    assert 'repositories."github.com/octo/hello"' in str(raised.value)


def test_missing_file(tmp_path: Path) -> None:
    path = tmp_path / "absent.toml"
    with pytest.raises(ConfigError, match="cannot read") as raised:
        load_config(path)
    assert str(path) in str(raised.value)


def test_directory_in_place_of_file(tmp_path: Path) -> None:
    with pytest.raises(ConfigError, match="cannot read") as raised:
        load_config(tmp_path)
    assert str(tmp_path) in str(raised.value)


def test_bytes_not_utf8(tmp_path: Path) -> None:
    path = tmp_path / "config.toml"
    path.write_bytes(b'[repositories."github.com/a/b"]\nreviewers = ["\xff"]\n')
    with pytest.raises(ConfigError, match="not valid TOML") as raised:
        load_config(path)
    assert str(path) in str(raised.value)


ERROR_CASES = [
    ("invalid toml", "[repositories\n", None),
    ("no repositories table", "", "repositories"),
    ("repositories string", 'repositories = "x"\n', "repositories must be a table"),
    ("repositories array", "repositories = [1]\n", "repositories must be a table"),
    ("unknown top-level key", 'colour = "red"\n[repositories]\n', "colour"),
    (
        "unknown repository key",
        section("github.com/a/b", '["x"]') + 'model = "m"\n',
        'repositories."github.com/a/b".model',
    ),
    (
        "malformed repository key",
        section("github.com/a", '["x"]'),
        'repositories."github.com/a"',
    ),
    (
        "empty key part",
        section("github.com//b", '["x"]'),
        'repositories."github.com//b"',
    ),
    (
        "missing reviewers",
        '[repositories."github.com/a/b"]\n' + REQUIRED_KEYS,
        'repositories."github.com/a/b".reviewers',
    ),
    (
        "empty entry",
        section("github.com/a/b", '[""]'),
        'repositories."github.com/a/b".reviewers',
    ),
    (
        "entry with whitespace",
        section("github.com/a/b", '["a b"]'),
        'repositories."github.com/a/b".reviewers',
    ),
]


@pytest.mark.parametrize(
    ("text", "key"),
    [(text, key) for _, text, key in ERROR_CASES],
    ids=[name for name, _, _ in ERROR_CASES],
)
def test_invalid_file_names_path_and_key(
    tmp_path: Path, text: str, key: str | None
) -> None:
    path = write(tmp_path, text)
    with pytest.raises(ConfigError) as raised:
        load_config(path)
    message = str(raised.value)
    assert str(path) in message
    if key is not None:
        assert key in message


def test_keys_equal_after_lowercasing_name_both(tmp_path: Path) -> None:
    path = write(
        tmp_path,
        section("github.com/a/b", '["x"]') + section("github.com/A/B", '["y"]'),
    )
    with pytest.raises(ConfigError) as raised:
        load_config(path)
    assert 'repositories."github.com/a/b"' in str(raised.value)
    assert 'repositories."github.com/A/B"' in str(raised.value)


def test_reviewers_may_be_empty(tmp_path: Path) -> None:
    path = write(tmp_path, section("github.com/a/b", "[]"))

    config = load_config(path)

    (repository,) = config.personal_repositories().values()
    assert repository.reviewers == []


def test_error_names_key_as_written(tmp_path: Path) -> None:
    path = write(tmp_path, section("GitHub.com/Cli/Cli", '[""]'))
    with pytest.raises(ConfigError) as raised:
        load_config(path)
    assert 'repositories."GitHub.com/Cli/Cli".reviewers' in str(raised.value)


KEY = "github.com/a/b"
TOML_KEY = f'repositories."{KEY}"'
BASE_LINES = {
    "reviewers": 'reviewers = ["x"]',
    "round_limit": "round_limit = 2",
    "checks": 'checks = [["true"]]',
    "command_timeout_seconds": "command_timeout_seconds = 60",
    "crashed_round_age_seconds": "crashed_round_age_seconds = 14400",
    "setup": 'setup = ["uv", "sync"]',
    "own_review": 'own_review = ["sq", "{worktree}", "{head}..{change}"]',
}
BASE_WORKER = {
    "profile": 'profile = "sdk"',
    "model": 'model = "m"',
    "timeout_seconds": "timeout_seconds = 60",
}


def section_text(
    lines: dict[str, str | None] | None = None,
    worker: dict[str, str | None] | None = None,
    with_worker: bool = True,
) -> str:
    merged = {**BASE_LINES, **(lines or {})}
    worker_lines = {**BASE_WORKER, **(worker or {})}
    text = f"[{TOML_KEY}]\n" + "".join(
        f"{line}\n" for line in merged.values() if line is not None
    )
    if with_worker:
        text += f"[{TOML_KEY}.worker]\n" + "".join(
            f"{line}\n" for line in worker_lines.values() if line is not None
        )
    return text


def load_section(tmp_path: Path, text: str) -> RepositoryConfig:
    return load_config(write(tmp_path, text)).personal_repositories()[KEY]


def load_error(tmp_path: Path, text: str) -> str:
    path = write(tmp_path, text)
    with pytest.raises(ConfigError) as raised:
        load_config(path)
    message = str(raised.value)
    assert str(path) in message
    return message


def test_full_section_loads(tmp_path: Path) -> None:
    section_model = load_config(write(tmp_path, FULL_SECTION)).personal_repositories()[
        "github.com/cli/cli"
    ]
    assert section_model.round_limit == 2
    assert section_model.setup == ["uv", "sync"]
    assert section_model.checks == [
        ["uv", "run", "pytest"],
        ["uv", "run", "ruff", "check"],
    ]
    assert section_model.own_review is not None
    assert "{head}..{change}" in section_model.own_review
    assert section_model.command_timeout_seconds == 1800
    assert section_model.worker == WorkerConfig(
        profile="sdk", model="claude-sonnet-5-5", timeout_seconds=3600
    )


def test_section_without_setup_and_own_review(tmp_path: Path) -> None:
    loaded = load_section(tmp_path, section_text({"setup": None, "own_review": None}))
    assert loaded.setup is None
    assert loaded.own_review is None


@pytest.mark.parametrize(
    "key",
    [
        "round_limit",
        "checks",
        "command_timeout_seconds",
        "crashed_round_age_seconds",
    ],
)
def test_missing_required_key(tmp_path: Path, key: str) -> None:
    message = load_error(tmp_path, section_text({key: None}))
    assert f"{TOML_KEY}.{key}" in message


def test_missing_worker(tmp_path: Path) -> None:
    message = load_error(tmp_path, section_text(with_worker=False))
    assert f"{TOML_KEY}.worker" in message


@pytest.mark.parametrize("key", ["profile", "model", "timeout_seconds"])
def test_missing_worker_key(tmp_path: Path, key: str) -> None:
    message = load_error(tmp_path, section_text(worker={key: None}))
    assert f"{TOML_KEY}.worker.{key}" in message


INVALID_VALUES: list[tuple[str, dict[str, str | None], dict[str, str | None], str]] = [
    ("zero round limit", {"round_limit": "round_limit = 0"}, {}, "round_limit"),
    ("no checks", {"checks": "checks = []"}, {}, "checks"),
    ("empty check", {"checks": "checks = [[]]"}, {}, "checks[0]"),
    ("empty argument", {"checks": 'checks = [["uv", ""]]'}, {}, "checks[0][1]"),
    ("check as string", {"checks": 'checks = ["uv run pytest"]'}, {}, "checks[0]"),
    ("setup as string", {"setup": 'setup = "uv sync"'}, {}, "setup"),
    ("empty setup", {"setup": "setup = []"}, {}, "setup"),
    (
        "zero command timeout",
        {"command_timeout_seconds": "command_timeout_seconds = 0"},
        {},
        "command_timeout_seconds",
    ),
    (
        "zero crashed-round age",
        {"crashed_round_age_seconds": "crashed_round_age_seconds = 0"},
        {},
        "crashed_round_age_seconds",
    ),
    (
        "empty requested reviewer",
        {"request_review_from": 'request_review_from = ""'},
        {},
        "request_review_from",
    ),
    (
        "requested reviewer with a space",
        {"request_review_from": 'request_review_from = "a b"'},
        {},
        "request_review_from",
    ),
    ("zero worker timeout", {}, {"timeout_seconds": "timeout_seconds = 0"}, "worker"),
    ("empty profile", {}, {"profile": 'profile = ""'}, "worker.profile"),
    ("unknown worker key", {}, {"extra": 'colour = "red"'}, "worker.colour"),
    (
        "unknown placeholder",
        {"own_review": 'own_review = ["sq", "{base}"]'},
        {},
        "{base}",
    ),
]


@pytest.mark.parametrize(
    ("lines", "worker", "expected"),
    [(lines, worker, expected) for _, lines, worker, expected in INVALID_VALUES],
    ids=[name for name, _, _, _ in INVALID_VALUES],
)
def test_invalid_value(
    tmp_path: Path,
    lines: dict[str, str | None],
    worker: dict[str, str | None],
    expected: str,
) -> None:
    assert expected in load_error(tmp_path, section_text(lines, worker))


def test_known_placeholders_load_and_checks_are_not_scanned(tmp_path: Path) -> None:
    loaded = load_section(
        tmp_path,
        section_text(
            {
                "own_review": 'own_review = ["{worktree}", "{head}", "{change}"]',
                "checks": 'checks = [["echo", "{anything}"]]',
            }
        ),
    )
    assert loaded.checks == [["echo", "{anything}"]]


def test_slice_100_section_names_every_missing_key(tmp_path: Path) -> None:
    message = load_error(tmp_path, f'[{TOML_KEY}]\nreviewers = ["x"]\n')
    for key in ("round_limit", "checks", "command_timeout_seconds", "worker"):
        assert f"{TOML_KEY}.{key}" in message


def test_review_request_keys_load(tmp_path: Path) -> None:
    loaded = load_section(
        tmp_path,
        section_text(
            {
                "request_review_from": 'request_review_from = "@copilot"',
                "request_review": "request_review = true",
            }
        ),
    )
    assert loaded.crashed_round_age_seconds == 14400
    assert loaded.request_review_from == "@copilot"
    assert loaded.request_review is True


def test_review_request_keys_are_optional(tmp_path: Path) -> None:
    loaded = load_section(tmp_path, section_text())
    assert loaded.request_review_from is None
    assert loaded.request_review is None


def test_request_review_false_loads_without_a_reviewer(tmp_path: Path) -> None:
    text = section_text({"request_review": "request_review = false"})
    assert load_section(tmp_path, text).request_review is False


def test_request_review_true_needs_a_reviewer(tmp_path: Path) -> None:
    text = section_text({"request_review": "request_review = true"})
    message = load_error(tmp_path, text)
    assert TOML_KEY in message
    assert "request_review = true needs request_review_from" in message


def test_slice_101_section_stops_loading(tmp_path: Path) -> None:
    text = section_text({"crashed_round_age_seconds": None})
    assert f"{TOML_KEY}.crashed_round_age_seconds" in load_error(tmp_path, text)


def test_watch_table_loads(tmp_path: Path) -> None:
    config = load_config(write(tmp_path, VALID + watch_table(120)))
    assert config.watch is not None
    assert config.watch.poll_seconds == 120


def test_file_without_a_watch_table_loads_as_before(tmp_path: Path) -> None:
    config = load_config(write(tmp_path, VALID))
    assert config.watch is None
    assert set(config.personal_repositories()) == {
        "github.com/cli/cli",
        "github.com/astral-sh/uv",
    }


@pytest.mark.parametrize(
    ("table", "key"),
    [
        (watch_table(0), "watch.poll_seconds"),
        ("[watch]\n", "watch.poll_seconds"),
        (watch_table(120) + 'colour = "red"\n', "watch.colour"),
    ],
    ids=["zero", "missing", "unknown key"],
)
def test_invalid_watch_table_names_the_key(
    tmp_path: Path, table: str, key: str
) -> None:
    assert key in load_error(tmp_path, VALID + table)


def test_require_watch_returns_the_table(tmp_path: Path) -> None:
    path = write(tmp_path, VALID + watch_table(30))
    assert require_watch(load_config(path), path) == WatchConfig(poll_seconds=30)


def test_require_watch_names_the_file_and_the_missing_key(tmp_path: Path) -> None:
    path = write(tmp_path, VALID)
    with pytest.raises(ConfigError) as raised:
        require_watch(load_config(path), path)
    assert str(path) in str(raised.value)
    assert "watch.poll_seconds" in str(raised.value)


def test_repository_key_lowercases_each_part() -> None:
    ref = PullRequestRef("GitHub.COM", "Astral-SH", "UV", 7)
    assert repository_key(ref) == "github.com/astral-sh/uv"


def test_lookup_finds_a_section_written_in_another_case(tmp_path: Path) -> None:
    path = write(tmp_path, VALID)
    ref = PullRequestRef("github.com", "astral-sh", "uv", 1)
    assert lookup_repository(load_config(path), ref, path).reviewers == ["a", "b"]


def with_merge_method(value: str | None) -> str:
    text = section("github.com/cli/cli", '["a"]')
    return text if value is None else f'{text}{MERGE_METHOD_KEY} = "{value}"\n'


@pytest.mark.parametrize("method", list(MergeMethod))
def test_each_merge_method_loads(tmp_path: Path, method: MergeMethod) -> None:
    config = load_config(write(tmp_path, with_merge_method(method.value)))
    assert config.personal_repositories()["github.com/cli/cli"].merge_method is method


def test_no_merge_method_is_none(tmp_path: Path) -> None:
    config = load_config(write(tmp_path, with_merge_method(None)))
    assert config.personal_repositories()["github.com/cli/cli"].merge_method is None


def test_an_unknown_merge_method_names_the_key_and_the_values(tmp_path: Path) -> None:
    with pytest.raises(ConfigError) as raised:
        load_config(write(tmp_path, with_merge_method("fast")))
    message = str(raised.value)
    assert MERGE_METHOD_KEY in message
    assert all(method.value in message for method in MergeMethod)


def test_the_merge_method_hint_names_key_values_section_and_path() -> None:
    path = Path("/home/someone/config.toml")
    hint = merge_method_hint("github.com/cli/cli", path)
    assert MERGE_METHOD_KEY in hint
    assert all(method.value in hint for method in MergeMethod)
    assert '[repositories."github.com/cli/cli"]' in hint
    assert "any letter case" in hint
    assert f"at the top of {path} for every repository" in hint


def with_default_merge_method(default: str, sections: str) -> str:
    return f'{MERGE_METHOD_KEY} = "{default}"\n\n{sections}'


def test_a_top_level_merge_method_applies_to_a_section_without_one(
    tmp_path: Path,
) -> None:
    text = with_default_merge_method("squash", with_merge_method(None))
    section_config = load_config(write(tmp_path, text)).personal_repositories()[
        "github.com/cli/cli"
    ]
    assert section_config.merge_method is MergeMethod.SQUASH
    assert section_config.merge_by is MergeMethod.SQUASH


def test_a_section_merge_method_overrides_the_top_level_one(tmp_path: Path) -> None:
    text = with_default_merge_method("squash", with_merge_method("rebase"))
    section_config = load_config(write(tmp_path, text)).personal_repositories()[
        "github.com/cli/cli"
    ]
    assert section_config.merge_by is MergeMethod.REBASE


def test_a_section_set_to_none_does_not_merge(tmp_path: Path) -> None:
    text = with_default_merge_method("squash", with_merge_method("none"))
    section_config = load_config(write(tmp_path, text)).personal_repositories()[
        "github.com/cli/cli"
    ]
    assert section_config.merge_method is MergeOff.NONE
    assert section_config.merge_by is None


def test_no_merge_method_anywhere_does_not_merge(tmp_path: Path) -> None:
    config = load_config(write(tmp_path, with_merge_method(None)))
    assert config.personal_repositories()["github.com/cli/cli"].merge_by is None


def test_none_at_the_top_is_refused_once_naming_the_top_level_key(
    tmp_path: Path,
) -> None:
    text = with_default_merge_method("none", with_merge_method(None))
    with pytest.raises(ConfigError) as raised:
        load_config(write(tmp_path, text))
    message = str(raised.value)
    assert f"is invalid: {MERGE_METHOD_KEY}:" in message
    assert "repositories" not in message


def test_an_unknown_section_merge_method_names_none_as_well(tmp_path: Path) -> None:
    with pytest.raises(ConfigError) as raised:
        load_config(write(tmp_path, with_merge_method("fast")))
    message = str(raised.value)
    assert f'repositories."github.com/cli/cli".{MERGE_METHOD_KEY}:' in message
    assert f"'{MergeOff.NONE}'" in message
    assert message.count(MERGE_METHOD_KEY) == 1
