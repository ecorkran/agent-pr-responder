"""The one environment for everything run in the worktree (design D4)."""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

from review_agent.process import GH_ENV_OVERRIDES

COPIED_NAMES = (
    "PATH",
    "HOME",
    "USER",
    "LANG",
    "LC_ALL",
    "TMPDIR",
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "NO_PROXY",
    "http_proxy",
    "https_proxy",
    "no_proxy",
    "SSL_CERT_FILE",
    "SSL_CERT_DIR",
)


def build_isolated_env(
    parent_env: Mapping[str, str], gh_config_dir: Path
) -> dict[str, str]:
    """Return an environment built from nothing: no host credential, no git config.

    Only `COPIED_NAMES` come from the parent, and only those it sets.
    """
    copied = {name: parent_env[name] for name in COPIED_NAMES if name in parent_env}
    return {
        **copied,
        "GH_CONFIG_DIR": str(gh_config_dir),
        **GH_ENV_OVERRIDES,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "credential.helper",
        "GIT_CONFIG_VALUE_0": "",
        "GIT_TERMINAL_PROMPT": "0",
    }
