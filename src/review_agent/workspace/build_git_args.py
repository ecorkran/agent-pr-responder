"""The one place git argument lists are built (design D3)."""

from __future__ import annotations

import os
from collections.abc import Sequence

NETWORK_SUBCOMMANDS = frozenset({"clone", "fetch", "push"})
GH_CREDENTIAL_HELPER = "!gh auth git-credential"


def build_git_args(arguments: Sequence[str]) -> list[str]:
    """Return `git` with hooks and fsmonitor off, then `arguments`.

    `clone`, `fetch` and `push` also get `gh` as the only credential helper, on
    the command line only, never written to the clone.
    """
    argv = [
        "git",
        "-c",
        f"core.hooksPath={os.devnull}",
        "-c",
        "core.fsmonitor=false",
    ]
    if arguments and arguments[0] in NETWORK_SUBCOMMANDS:
        argv += [
            "-c",
            "credential.helper=",
            "-c",
            f"credential.helper={GH_CREDENTIAL_HELPER}",
        ]
    return argv + list(arguments)
