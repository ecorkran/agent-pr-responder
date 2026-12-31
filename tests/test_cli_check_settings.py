"""The `check-settings` command, through Typer (slice 110 design, D2)."""

from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner, Result

from agent_pr_responder.cli import app
from tests.support.replaying_runner import failing_runner

EXAMPLE = Path(__file__).parent.parent / "docs" / "team-settings.example.toml"


def check(path: Path, home: Path) -> Result:
    """Run the command with no configuration in `home` and no host to call."""
    return CliRunner().invoke(
        app,
        ["check-settings", str(path)],
        obj=failing_runner(),
        env={"HOME": str(home)},
    )


def test_the_example_is_valid(tmp_path: Path) -> None:
    outcome = check(EXAMPLE, tmp_path)
    assert (outcome.exit_code, outcome.stderr) == (0, "")
    assert outcome.stdout.startswith(f"{EXAMPLE} is valid. Not checked: model names")


def test_a_wrong_mode_is_named_with_the_allowed_ones(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    wrong = tmp_path / "wrong.toml"
    wrong.write_text(text.replace('\nrespond = "list"', '\nrespond = "lst"'))
    outcome = check(wrong, tmp_path)
    assert (outcome.exit_code, outcome.stdout) == (1, "")
    assert "defaults.respond: Input should be 'off', 'list' or 'fix'" in outcome.stderr


@pytest.mark.parametrize("content", [None, b"\xff"], ids=["missing", "not UTF-8"])
def test_a_file_that_cannot_be_read_is_named(
    tmp_path: Path, content: bytes | None
) -> None:
    path = tmp_path / "settings.toml"
    if content is not None:
        path.write_bytes(content)
    outcome = check(path, tmp_path)
    assert (outcome.exit_code, outcome.stdout) == (1, "")
    assert f"error: cannot read {path}" in outcome.stderr
