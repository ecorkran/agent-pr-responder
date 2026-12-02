import subprocess
import sys

MODULES = [
    "review_agent.review_state",
    "review_agent.config",
    "review_agent.target",
    "review_agent.process",
    "review_agent.host.port",
    "review_agent.host.github",
    "review_agent.findings",
    "review_agent.round_record",
    "review_agent.round",
    "review_agent.end",
    "review_agent.measure",
    "review_agent.workspace",
    "review_agent.worker",
    "review_agent.worker_user",
    "review_agent.watch",
]


def test_library_modules_do_not_import_cli_or_typer() -> None:
    code = (
        "import importlib, sys\n"
        f"for name in {MODULES!r}:\n"
        "    importlib.import_module(name)\n"
        "print(sorted(m for m in ('typer', 'review_agent.cli') if m in sys.modules))\n"
    )
    completed = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert completed.stdout.strip() == "[]"
