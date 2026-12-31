"""Who an app is on its host (slice 110 design, D5)."""

from __future__ import annotations

import logging
from urllib.parse import quote

from pydantic import BaseModel, ValidationError

from agent_pr_responder.config import AppConfig
from agent_pr_responder.errors import ConfigError, HostError
from agent_pr_responder.host.call_kind import READ_CALL
from agent_pr_responder.host.credentials import HostCredentials
from agent_pr_responder.host.gh_calls import exit_error
from agent_pr_responder.host.gh_runner import GhRunner
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.host.github_rules import build_rest_argv
from agent_pr_responder.logins import BOT_SUFFIX, login_in
from agent_pr_responder.process import CommandRunner
from agent_pr_responder.validation_message import describe_validation_error
from agent_pr_responder.workspace.commit_identity import CommitIdentity

logger = logging.getLogger(__name__)

ACCOUNT_READ = "the app's account"


class _Account(BaseModel):
    id: int


def read_app_identity(
    runner: CommandRunner, credentials: HostCredentials, app: AppConfig
) -> CommitIdentity:
    """Check that the token is the app's, and return what its commits are by.

    With a wrong `slug` the instance would not know its own comments again.
    GitHub links a commit to the app by the address.

    Raises:
        ConfigError: the host knows the token's account by another name.
        HostError: the host could not be asked, or gave no account id.
    """
    name = f"{app.slug}{BOT_SUFFIX}"
    viewer = GitHubHost(runner, PAGE_SIZE, credentials).identify_operator(app.host)
    if not login_in(viewer.login, [name]):
        raise ConfigError(
            f"app.slug is {app.slug!r}, but {app.host} knows the app as "
            f"{viewer.login!r}: write the name there without {BOT_SUFFIX}"
        )
    number = _read_account_id(GhRunner(runner, credentials), app.host, viewer.login)
    address = f"{number}+{viewer.login}@users.noreply.{app.host}"
    return CommitIdentity(viewer.login, address)


def _read_account_id(gh: GhRunner, host: str, login: str) -> int:
    result = gh.run(build_rest_argv(host, f"users/{quote(login, safe='')}"))
    if result.returncode != 0:
        raise exit_error(result, ACCOUNT_READ, READ_CALL)
    try:
        return _Account.model_validate_json(result.stdout).id
    except ValidationError as error:
        logger.exception("%s: response does not match", ACCOUNT_READ)
        raise HostError(
            f"{ACCOUNT_READ}: response does not match: "
            f"{describe_validation_error(error)}"
        ) from error
