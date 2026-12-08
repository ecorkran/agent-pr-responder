import subprocess
import sys

MODULES = [
    "agent_review.review_state",
    "agent_review.config",
    "agent_review.target",
    "agent_review.process",
    "agent_review.host.port",
    "agent_review.host.github",
    "agent_review.findings",
    "agent_review.round_record",
    "agent_review.round",
    "agent_review.end",
    "agent_review.measure",
    "agent_review.workspace",
    "agent_review.worker",
    "agent_review.worker_user",
    "agent_review.watch",
]


def test_library_modules_do_not_import_cli_or_typer() -> None:
    code = (
        "import importlib, sys\n"
        f"for name in {MODULES!r}:\n"
        "    importlib.import_module(name)\n"
        "print(sorted(m for m in ('typer', 'agent_review.cli') if m in sys.modules))\n"
    )
    completed = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert completed.stdout.strip() == "[]"
