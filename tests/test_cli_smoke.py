from typer.testing import CliRunner

from agent_pr_responder.cli import app


def test_help_exits_zero() -> None:
    result = CliRunner().invoke(app, ["--help"])
    assert result.exit_code == 0
