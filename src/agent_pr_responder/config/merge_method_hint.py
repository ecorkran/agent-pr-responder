"""The sentence that says how to turn merging on (slice 104 design, D6)."""

from __future__ import annotations

from pathlib import Path

from agent_pr_responder.config.repository_config import MERGE_METHOD_KEY
from agent_pr_responder.host.port import MergeMethod


def merge_method_hint(section: str, config_path: Path) -> str:
    """Return how to set `merge_method` for the repository's `section`.

    `section` is the `Config.repositories` key of the repository, which is
    lowercased: the file may write the same section in another letter case, so
    the sentence says that the case does not matter.
    """
    values = ", ".join(f'"{method}"' for method in MergeMethod)
    return (
        f"to merge passing pull requests, set {MERGE_METHOD_KEY} "
        f"(one of {values}) at the top of {config_path} for every repository, "
        f'or in [repositories."{section}"] for this one, '
        "a section whose name may be written in any letter case"
    )
