"""What the guides tell people to write is accepted, and their links resolve."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from agent_pr_responder.config import load_config
from agent_pr_responder.team_settings import parse_team_file

ROOT = Path(__file__).parent.parent
GUIDES = sorted([ROOT / "README.md", *(ROOT / "docs").glob("*.md")])
LINK = re.compile(r"\]\((?!https?://|#)([^)#]+)(?:#[^)]*)?\)")
TOML_BLOCK = re.compile(r"^```toml\n(.*?)^```", re.DOTALL | re.MULTILINE)
PLACEHOLDER = re.compile(r"<([A-Z-]+)>")


def toml_blocks(name: str) -> list[str]:
    """The TOML of a guide, with a plain value for each placeholder."""
    text = (ROOT / "docs" / name).read_text(encoding="utf-8")
    return [PLACEHOLDER.sub(r"\1", block) for block in TOML_BLOCK.findall(text)]


@pytest.mark.parametrize("guide", GUIDES, ids=lambda path: path.name)
def test_every_link_to_a_file_resolves(guide: Path) -> None:
    for target in LINK.findall(guide.read_text(encoding="utf-8")):
        assert (guide.parent / target).exists(), target


def test_the_configuration_of_a_shared_instance_loads(tmp_path: Path) -> None:
    config, minimal = toml_blocks("shared-instance.md")
    path = tmp_path / "config.toml"
    path.write_text(config, encoding="utf-8")
    app, service = load_config(path).shared_instance()
    assert app.slug == "APP-SLUG"
    assert service.repository("github.com/owner/repository") is not None
    assert parse_team_file(minimal).reviewers == ["REVIEWER-LOGIN"]


def test_a_persons_table_fits_a_teams_file() -> None:
    team = (
        'reviewers = ["reviewer"]\nround_limit = 2\nchecks = [["true"]]\n'
        'merge_method = "squash"\n'
    )
    blocks = toml_blocks("team-settings.md")
    assert len(blocks) == 2
    for block in blocks:
        assert parse_team_file(team + block).people["your-login"].respond == "fix"
