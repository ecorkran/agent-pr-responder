"""Reads of one repository for a shared instance (slice 110 design, D6)."""

from __future__ import annotations

from agent_pr_responder.errors import HostError
from agent_pr_responder.host.gh_calls import (
    build_argv,
    checked_pull_request_url,
    read_call,
    read_pages,
)
from agent_pr_responder.host.gh_runner import GhRunner
from agent_pr_responder.host.github_queries import (
    REPOSITORY_PULL_REQUESTS_QUERY,
    SETTINGS_FILE_QUERY,
)
from agent_pr_responder.host.github_responses import (
    Connection,
    RepositoryPullRequestNode,
    RepositoryPullRequestsResponse,
    SettingsBlob,
    SettingsFileResponse,
)
from agent_pr_responder.host.port import OpenPullRequest, RepositoryPullRequests

SETTINGS_FILE_READ = "settings file"
REPOSITORY_PULL_REQUESTS_READ = "repository's open pull requests"
# Git's name for a file on the default branch, whatever that branch is called.
DEFAULT_BRANCH_FILE = "HEAD:{path}"


def read_settings_file(
    gh: GhRunner, host: str, owner: str, name: str, path: str
) -> str | None:
    """Return the text of `path` on the default branch; None when it is not there.

    Raises:
        HostError: the repository cannot be read, or the path is no text file.
    """
    fields = _fields(owner, name, path)
    argv = build_argv(host, SETTINGS_FILE_QUERY, fields, {})
    response = read_call(gh, argv, SETTINGS_FILE_READ, SettingsFileResponse)
    if response.data is None or response.data.repository is None:
        raise _no_repository(SETTINGS_FILE_READ, host, owner, name)
    return _text(response.data.repository.object, path)


def read_repository_pull_requests(
    gh: GhRunner, page_size: int, host: str, owner: str, name: str, path: str
) -> RepositoryPullRequests:
    """Return the open pull requests of `owner/name` with its settings file.

    Raises:
        HostError: a page cannot be read, there are more than the bound, a URL
            names no pull request, or the path is no text file.
    """
    settings: list[SettingsBlob | None] = []

    def fetch(cursor: str | None) -> Connection[RepositoryPullRequestNode]:
        fields = _fields(owner, name, path)
        if cursor is not None:
            fields["cursor"] = cursor
        typed = {"pageSize": page_size}
        argv = build_argv(host, REPOSITORY_PULL_REQUESTS_QUERY, fields, typed)
        response = read_call(
            gh, argv, REPOSITORY_PULL_REQUESTS_READ, RepositoryPullRequestsResponse
        )
        if response.data is None or response.data.repository is None:
            raise _no_repository(REPOSITORY_PULL_REQUESTS_READ, host, owner, name)
        settings.append(response.data.repository.object)
        return response.data.repository.pullRequests

    nodes = read_pages(fetch, REPOSITORY_PULL_REQUESTS_READ)
    return RepositoryPullRequests(
        # The first page's: one poll goes by one state of the file.
        settings_text=_text(settings[0], path),
        pull_requests=tuple(_to_open_pull_request(node) for node in nodes),
    )


def _fields(owner: str, name: str, path: str) -> dict[str, str]:
    expression = DEFAULT_BRANCH_FILE.format(path=path)
    return {"owner": owner, "name": name, "settings": expression}


def _text(blob: SettingsBlob | None, path: str) -> str | None:
    if blob is None:
        return None
    if blob.text is None or blob.isTruncated:
        raise HostError(f"{SETTINGS_FILE_READ}: {path} is no text file, or too long")
    return blob.text


def _to_open_pull_request(node: RepositoryPullRequestNode) -> OpenPullRequest:
    author = node.author
    return OpenPullRequest(
        url=checked_pull_request_url(node.url, REPOSITORY_PULL_REQUESTS_READ),
        author_login=None if author is None else author.login,
        author_is_bot=author is not None and author.is_bot,
        is_draft=node.isDraft,
        is_cross_repository=node.isCrossRepository,
        head_sha=node.headRefOid,
    )


def _no_repository(read_name: str, host: str, owner: str, name: str) -> HostError:
    return HostError(f"{read_name}: no repository {owner}/{name} on {host}")
