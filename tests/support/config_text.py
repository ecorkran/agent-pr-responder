"""The keys every repository section must hold, for tests that write one."""

from __future__ import annotations

from agent_pr_responder.config import RepositoryConfig, WorkerConfig

REQUIRED_KEYS = (
    "round_limit = 2\n"
    'checks = [["true"]]\n'
    "command_timeout_seconds = 60\n"
    "crashed_round_age_seconds = 14400\n"
    'worker = { profile = "sdk", model = "claude-sonnet-5-5", timeout_seconds = 600 }\n'
)


def section(key: str, reviewers: str) -> str:
    """Return a whole section for `key` whose reviewers line is `reviewers`."""
    return f'[repositories."{key}"]\nreviewers = {reviewers}\n{REQUIRED_KEYS}'


def watch_table(poll_seconds: int) -> str:
    """Return the `[watch]` table with this interval."""
    return f"[watch]\npoll_seconds = {poll_seconds}\n"


def repository_config(reviewers: list[str]) -> RepositoryConfig:
    """Return a section model with the required keys and these reviewers."""
    return RepositoryConfig(
        reviewers=reviewers,
        round_limit=2,
        checks=[["true"]],
        command_timeout_seconds=60,
        crashed_round_age_seconds=14400,
        worker=WorkerConfig(
            profile="sdk", model="claude-sonnet-5-5", timeout_seconds=600
        ),
    )
