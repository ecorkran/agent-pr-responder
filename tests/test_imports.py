import subprocess
import sys

MODULES = [
    "agent_pr_responder.review_state",
    "agent_pr_responder.config",
    "agent_pr_responder.target",
    "agent_pr_responder.process",
    "agent_pr_responder.host.port",
    "agent_pr_responder.host.github",
    "agent_pr_responder.findings",
    "agent_pr_responder.round_record",
    "agent_pr_responder.round",
    "agent_pr_responder.end",
    "agent_pr_responder.measure",
    "agent_pr_responder.workspace",
    "agent_pr_responder.worker",
    "agent_pr_responder.worker_user",
    "agent_pr_responder.watch",
]


def test_library_modules_do_not_import_cli_or_typer() -> None:
    code = (
        "import importlib, sys\n"
        f"for name in {MODULES!r}:\n"
        "    importlib.import_module(name)\n"
        "unwanted = ('typer', 'agent_pr_responder.cli')\n"
        "print(sorted(m for m in unwanted if m in sys.modules))\n"
    )
    completed = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert completed.stdout.strip() == "[]"
