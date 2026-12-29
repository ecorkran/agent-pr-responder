"""Build `gh` calls and check what they return."""

from __future__ import annotations

import json
import logging
import os
from collections.abc import Callable, Mapping
from typing import Any

from pydantic import BaseModel, ValidationError

from agent_pr_responder.errors import HostError, HostWriteError, TargetError
from agent_pr_responder.host.call_kind import READ_CALL, CallKind
from agent_pr_responder.host.github_responses import (
    Connection,
    GraphQLResponse,
    RepositoryData,
)
from agent_pr_responder.process import GH_ENV_OVERRIDES, CommandResult, CommandRunner
from agent_pr_responder.target import PullRequestRef, parse_pull_request_url
from agent_pr_responder.validation_message import describe_validation_error

logger = logging.getLogger(__name__)

MAX_PAGES = 10
GH_TIMEOUT_SECONDS = 60


def build_argv(
    host: str, query: str, fields: Mapping[str, str], typed: Mapping[str, int]
) -> list[str]:
    """Return the `gh api graphql` argv: `-f` for strings, `-F` for integers."""
    argv = ["gh", "api", "graphql", f"--hostname={host}", "-f", f"query={query}"]
    for name, value in fields.items():
        argv += ["-f", f"{name}={value}"]
    for name, number in typed.items():
        argv += ["-F", f"{name}={number}"]
    return argv


def gh_env() -> dict[str, str]:
    """Return the parent's environment with prompts, banners and colour off."""
    return {**os.environ, **GH_ENV_OVERRIDES}


def read_call[ResponseT: BaseModel](
    runner: CommandRunner, argv: list[str], read_name: str, model: type[ResponseT]
) -> ResponseT:
    """Run one `gh` read and check its response against `model`.

    Raises:
        HostError: the read failed or its response does not match the query.
    """
    result = runner.run(argv, timeout=GH_TIMEOUT_SECONDS, env=gh_env())
    return read_response(result, read_name, model, READ_CALL)


def read_response[ResponseT: BaseModel](
    result: CommandResult, name: str, model: type[ResponseT], kind: CallKind
) -> ResponseT:
    """Check a `gh api graphql` result and validate it against `model`.

    In order: stdout must parse as JSON (else the exit code or the decoder's
    message is reported); a non-empty `errors` array fails whatever the exit
    code; a non-zero exit fails with `gh`'s stderr; then `model` validates.

    Raises:
        HostError | HostWriteError: `kind`'s error, naming the call.
    """
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        if result.returncode != 0:
            logger.exception("%s%s: gh exited %s", kind.prefix, name, result.returncode)
            raise exit_error(result, name, kind) from error
        logger.exception("%s%s: response is not JSON", kind.prefix, name)
        raise kind.error(
            f"{kind.prefix}{name}: response is not JSON: {error}"
        ) from error
    envelope = _validate(GraphQLResponse[Any], payload, name, kind)
    if envelope.errors:
        messages = "; ".join(item.message for item in envelope.errors)
        raise kind.error(f"{kind.prefix}{name} failed: {messages}")
    if result.returncode != 0:
        raise exit_error(result, name, kind)
    return _validate(model, payload, name, kind)


def exit_error(
    result: CommandResult, name: str, kind: CallKind
) -> HostError | HostWriteError:
    """Return the error for a non-zero `gh` exit."""
    return kind.error(
        f"gh failed {kind.verb} {name} (exit {result.returncode}): "
        f"{' '.join(result.stderr.split())}"
    )


def read_pages[NodeT](
    fetch_page: Callable[[str | None], Connection[NodeT]], read_name: str
) -> list[NodeT]:
    """Read every page of a list, at most `MAX_PAGES`, joining nodes in order."""
    nodes: list[NodeT] = []
    cursor: str | None = None
    for page_number in range(1, MAX_PAGES + 1):
        page = fetch_page(cursor)
        nodes.extend(page.nodes)
        if not page.pageInfo.hasNextPage:
            return nodes
        if page.pageInfo.endCursor is None:
            raise HostError(
                f"{read_name}: page {page_number} reports a further page "
                "but gives no cursor"
            )
        cursor = page.pageInfo.endCursor
    raise HostError(f"{read_name}: more than {MAX_PAGES} pages; stopped at the bound")


def pull_request_of[PullRequestT](
    data: RepositoryData[PullRequestT] | None, read_name: str, ref: PullRequestRef
) -> PullRequestT:
    """Return the pull request in `data`, or fail naming the read."""
    if data is None or data.repository is None or data.repository.pullRequest is None:
        raise HostError(
            f"{read_name}: no pull request {ref.owner}/{ref.repository}#{ref.number} "
            f"on {ref.host}"
        )
    return data.repository.pullRequest


def checked_pull_request_url(url: str, read_name: str) -> str:
    """Return `url` if it names a pull request.

    Raises:
        HostError: it does not; the message names the read.
    """
    try:
        parse_pull_request_url(url)
    except TargetError as error:
        logger.exception("%s: cannot use %r", read_name, url)
        raise HostError(f"{read_name}: {error}") from error
    return url


def _validate[ModelT: BaseModel](
    model: type[ModelT], payload: object, name: str, kind: CallKind
) -> ModelT:
    """Validate a parsed response, mapping a failure to `kind`'s error."""
    try:
        return model.model_validate(payload)
    except ValidationError as error:
        logger.exception("%s%s: response does not match", kind.prefix, name)
        raise kind.error(
            f"{kind.prefix}{name}: response does not match the query: "
            f"{describe_validation_error(error)}"
        ) from error
