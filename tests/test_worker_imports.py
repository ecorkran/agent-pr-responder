import re
import subprocess
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "src"
IMPORTS_SQUADRON = re.compile(r"^\s*(from|import)\s+squadron\b", re.MULTILINE)
ONLY_IMPORTER = SOURCE / "review_agent" / "worker" / "child.py"


def test_only_the_child_imports_squadron() -> None:
    importers = [
        path
        for path in sorted(SOURCE.rglob("*.py"))
        if IMPORTS_SQUADRON.search(path.read_text(encoding="utf-8"))
    ]
    assert importers == [ONLY_IMPORTER]


def test_worker_package_loads_neither_squadron_nor_typer() -> None:
    code = (
        "import sys, review_agent.worker\n"
        "loaded = {name.split('.')[0] for name in sys.modules}\n"
        "print(sorted(loaded & {'squadron', 'typer'}))\n"
    )
    completed = subprocess.run(
        [sys.executable, "-I", "-c", code], capture_output=True, text=True, check=True
    )
    assert completed.stdout.strip() == "[]"
