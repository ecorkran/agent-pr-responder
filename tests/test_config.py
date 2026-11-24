from pathlib import Path

import pytest

from review_agent.config import load_config, lookup_repository
from review_agent.errors import ConfigError, RepositoryNotConfiguredError
from review_agent.target import PullRequestRef

VALID = """
[repositories."github.com/cli/cli"]
reviewers = ["copilot-pull-request-reviewer"]

[repositories."GitHub.com/Astral-SH/uv"]
reviewers = ["a", "b"]
"""


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "config.toml"
    path.write_text(text, encoding="utf-8")
    return path


def test_valid_file_loads_with_lowercased_keys(tmp_path: Path) -> None:
    config = load_config(write(tmp_path, VALID))
    assert set(config.repositories) == {"github.com/cli/cli", "github.com/astral-sh/uv"}
    assert config.repositories["github.com/astral-sh/uv"].reviewers == ["a", "b"]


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
        '[repositories."github.com/a/b"]\nreviewers = ["x"]\nmodel = "m"\n',
        'repositories."github.com/a/b".model',
    ),
    (
        "malformed repository key",
        '[repositories."github.com/a"]\nreviewers = ["x"]\n',
        'repositories."github.com/a"',
    ),
    (
        "empty key part",
        '[repositories."github.com//b"]\nreviewers = ["x"]\n',
        'repositories."github.com//b"',
    ),
    (
        "missing reviewers",
        '[repositories."github.com/a/b"]\n',
        'repositories."github.com/a/b".reviewers',
    ),
    (
        "empty reviewers",
        '[repositories."github.com/a/b"]\nreviewers = []\n',
        'repositories."github.com/a/b".reviewers',
    ),
    (
        "empty entry",
        '[repositories."github.com/a/b"]\nreviewers = [""]\n',
        'repositories."github.com/a/b".reviewers',
    ),
    (
        "entry with whitespace",
        '[repositories."github.com/a/b"]\nreviewers = ["a b"]\n',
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
        '[repositories."github.com/a/b"]\nreviewers = ["x"]\n'
        '[repositories."github.com/A/B"]\nreviewers = ["y"]\n',
    )
    with pytest.raises(ConfigError) as raised:
        load_config(path)
    assert 'repositories."github.com/a/b"' in str(raised.value)
    assert 'repositories."github.com/A/B"' in str(raised.value)


def test_error_names_key_as_written(tmp_path: Path) -> None:
    path = write(tmp_path, '[repositories."GitHub.com/Cli/Cli"]\nreviewers = []\n')
    with pytest.raises(ConfigError) as raised:
        load_config(path)
    assert 'repositories."GitHub.com/Cli/Cli".reviewers' in str(raised.value)
