"""The one environment for everything run in the worktree (design D4)."""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

from agent_pr_responder.process import GH_CONFIG_DIR_VARIABLE, GH_ENV_OVERRIDES, OsUser
from agent_pr_responder.workspace.workspace_paths import JobPaths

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

# The worker's own model sign-in from `claude setup-token`, when one person's
# instance is given one; no host credential. Without it the worker uses the
# sign-in in its home, which it can read just the same.
MODEL_TOKEN_NAME = "CLAUDE_CODE_OAUTH_TOKEN"


GIT_CREDENTIAL_HELPER_KEY = "credential.helper"
GIT_EXCLUDES_FILE_KEY = "core.excludesFile"
GIT_ATTRIBUTES_FILE_KEY = "core.attributesFile"


def build_isolated_env(
    parent_env: Mapping[str, str],
    gh_config_dir: Path,
    git_global_config: Path,
    worker_user: OsUser | None,
    job_home: JobPaths | None = None,
) -> dict[str, str]:
    """Return an environment built from nothing: no host credential, no git config.

    Only `COPIED_NAMES` come from the parent, and only those it sets.

    With a worker user, `HOME` and `USER` are that user's, and git reads
    `git_global_config` (which holds only the worktree as a safe directory).
    Root's own git calls share this environment, and git takes its default
    ignore and attributes files from `HOME`, which that user can write: so both
    are set to the null device. Without a worker user, `git_global_config` is
    not used and git reads no global configuration.

    With `job_home`, a shared instance's job, the home and the temporary
    directory are the job's own, and the model's sign-in is not here: it is given
    only to the commands that call the model (slice 110 design, D10).
    """
    names = COPIED_NAMES if job_home else (*COPIED_NAMES, MODEL_TOKEN_NAME)
    copied = {name: parent_env[name] for name in names if name in parent_env}
    git_keys = [(GIT_CREDENTIAL_HELPER_KEY, "")]
    if worker_user is None:
        global_config = os.devnull
        user_names: dict[str, str] = {}
    else:
        global_config = str(git_global_config)
        user_names = {"HOME": str(worker_user.home), "USER": worker_user.name}
        git_keys += [
            (GIT_EXCLUDES_FILE_KEY, os.devnull),
            (GIT_ATTRIBUTES_FILE_KEY, os.devnull),
        ]
    if job_home is not None:
        user_names |= {
            "HOME": str(job_home.home),
            "TMPDIR": str(job_home.temporary),
        }
    numbered = {
        name: value
        for index, (key, value) in enumerate(git_keys)
        for name, value in (
            (f"GIT_CONFIG_KEY_{index}", key),
            (f"GIT_CONFIG_VALUE_{index}", value),
        )
    }
    return {
        **copied,
        **user_names,
        GH_CONFIG_DIR_VARIABLE: str(gh_config_dir),
        **GH_ENV_OVERRIDES,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": global_config,
        "GIT_CONFIG_COUNT": str(len(git_keys)),
        **numbered,
        "GIT_TERMINAL_PROMPT": "0",
    }
