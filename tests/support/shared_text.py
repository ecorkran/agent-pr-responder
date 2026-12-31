"""The configuration of a shared instance, for tests that write one."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from tests.support.app_api import CLIENT_ID, SLUG
from tests.support.config_text import watch_table

SHARED_REPOSITORY = "github.com/owner/name"
MODEL_VARIABLE = "TEST_MODEL_KEY"


def shared_text(
    repositories: Mapping[str, int] | None = None,
    *,
    key_file: Path = Path("/keys/app.pem"),
    keys: str = "",
    poll_seconds: int = 120,
) -> str:
    """A whole file: each repository with its daily limit, and `[shared]` lines."""
    limits = {SHARED_REPOSITORY: 20} if repositories is None else repositories
    tables = "".join(
        f'[shared.repositories."{key}"]\ndaily_jobs = {limit}\n'
        for key, limit in limits.items()
    )
    return (
        f"{watch_table(poll_seconds)}"
        "[app]\n"
        'host = "github.com"\n'
        f'slug = "{SLUG}"\n'
        f'client_id = "{CLIENT_ID}"\n'
        f'private_key_file = "{key_file}"\n'
        "[shared]\n"
        'default_model = "standard"\n'
        f'model_env = ["{MODEL_VARIABLE}"]\n'
        "command_timeout_seconds = 60\n"
        "crashed_round_age_seconds = 14400\n"
        f"{keys}"
        "[shared.models.standard]\n"
        'profile = "sdk"\n'
        'model = "claude-sonnet-5-5"\n'
        "timeout_seconds = 600\n"
        "[shared.models.strong]\n"
        'profile = "sdk"\n'
        'model = "claude-opus-5-6"\n'
        "timeout_seconds = 900\n"
        f"{tables}"
    )
