"""The file of a shared instance (slice 110 design, D1)."""

from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from agent_pr_responder.cli import app
from agent_pr_responder.config import WorkerConfig, load_config
from agent_pr_responder.errors import ConfigError
from tests.support.app_api import SLUG
from tests.support.config_text import section
from tests.support.recording_runner import RecordingRunner
from tests.support.shared_text import (
    MODEL_VARIABLE,
    SHARED_REPOSITORY,
    shared_text,
)
from tests.support.workspace_setup import write_global_config

VALID = shared_text()


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "config.toml"
    path.write_text(text, encoding="utf-8")
    return path


def without_table(text: str, name: str) -> str:
    """`text` without the lines of the table `[name]`."""
    before, _, rest = text.partition(f"[{name}]\n")
    return before + "[" + rest.partition("\n[")[2]


def test_a_shared_file_loads(tmp_path: Path) -> None:
    text = shared_text({"github.com/Owner/Name": 3})
    config = load_config(write(tmp_path, text))
    assert config.repositories is None
    assert config.app is not None and config.app.slug == SLUG
    shared = config.shared
    assert shared is not None
    assert {k: r.daily_jobs for k, r in shared.repositories.items()} == {
        "github.com/Owner/Name": 3
    }
    assert shared.repository("GitHub.com/owner/name") is not None
    assert shared.repository("github.com/owner/other") is None
    assert shared.model_env == [MODEL_VARIABLE]
    assert shared.own_review is None
    assert shared.models[shared.default_model] == WorkerConfig(
        profile="sdk", model="claude-sonnet-5-5", timeout_seconds=600
    )


ERRORS = [
    ("both kinds", VALID + section("github.com/a/b", '["x"]'), "cannot stand in one"),
    ("neither", "[watch]\npoll_seconds = 1\n", "repositories is missing, or shared"),
    ("no app", without_table(VALID, "app"), "shared needs [app]"),
    (
        "app for one person",
        without_table(VALID, "shared").partition("[shared")[0]
        + section("github.com/a/b", '["x"]'),
        "app needs [shared]",
    ),
    (
        "unknown default model",
        VALID.replace('default_model = "standard"', 'default_model = "big"'),
        "default_model 'big' is not in shared.models, which has standard, strong",
    ),
    (
        "another host",
        shared_text({"example.ghe.com/owner/name": 1}),
        'shared.repositories."example.ghe.com/owner/name" is not on app.host',
    ),
    (
        "no jobs",
        shared_text({SHARED_REPOSITORY: 0}),
        f'shared.repositories."{SHARED_REPOSITORY}".daily_jobs',
    ),
    ("no repository", shared_text({}), "shared.repositories"),
    (
        "short key",
        shared_text({"github.com/name": 1}),
        'shared.repositories."github.com/name" must be "host/owner/name"',
    ),
    (
        "same repository twice",
        shared_text({"github.com/a/b": 1, "github.com/A/b": 1}),
        'shared.repositories."github.com/a/b" and shared.repositories."github.com/A/b"',
    ),
    (
        "merge method at the top",
        'merge_method = "squash"\n' + VALID,
        "merge_method is each team's",
    ),
    (
        "unknown placeholder",
        shared_text(keys='own_review = ["sq", "{base}"]\n'),
        "shared.own_review: Value error, unknown placeholder {base}",
    ),
    (
        "a value for a name",
        VALID.replace(f'"{MODEL_VARIABLE}"', '"NAME=value"'),
        "shared.model_env[0]",
    ),
    ("unknown key", shared_text(keys="round_limit = 2\n"), "shared.round_limit"),
    ("wrong app", VALID.replace(SLUG, f"{SLUG}[bot]"), "app.slug"),
]


@pytest.mark.parametrize(
    ("text", "message"),
    [(text, message) for _, text, message in ERRORS],
    ids=[name for name, _, _ in ERRORS],
)
def test_a_wrong_file_names_its_key(tmp_path: Path, text: str, message: str) -> None:
    path = write(tmp_path, text)
    with pytest.raises(ConfigError) as caught:
        load_config(path)
    assert message in str(caught.value)
    assert str(path) in str(caught.value)


@pytest.mark.usefixtures("restored_sigterm")
@pytest.mark.parametrize(
    "command",
    [
        ["findings", "https://github.com/owner/name/pull/1"],
        ["respond", "https://github.com/owner/name/pull/1"],
        ["end", "https://github.com/owner/name/pull/1"],
        ["report"],
        ["watch", "--once"],
    ],
    ids=lambda command: command[0],
)
def test_no_command_runs_a_shared_file_yet(tmp_path: Path, command: list[str]) -> None:
    path = tmp_path / ".config" / "agent-pr-responder"
    path.mkdir(parents=True)
    write(path, VALID)
    # `respond` reads the commit identity first, which is local.
    runner = RecordingRunner()
    env = {
        "HOME": str(tmp_path),
        "XDG_STATE_HOME": str(tmp_path / "state"),
        "GIT_CONFIG_GLOBAL": str(write_global_config(tmp_path)),
    }
    outcome = CliRunner().invoke(app, command, obj=runner, env=env)
    assert runner.calls == runner.git_calls()
    assert outcome.exit_code == 1
    assert outcome.stdout == ""
    assert "error: the configuration has [shared]: that is not built yet" in (
        outcome.stderr
    )
