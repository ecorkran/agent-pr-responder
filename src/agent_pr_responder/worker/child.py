"""The worker child: one prompt in, the agent's final message out (design D7).

The only module that imports Squadron. Every Squadron import is inside a
function, or under TYPE_CHECKING: `python -m` runs this module's top level
before `main` points file descriptor 1 at stderr.
"""

from __future__ import annotations

import asyncio
import logging
import os
import signal
import sys
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.errors import WorkerError
from agent_pr_responder.listing.list_prompt import LIST_INSTRUCTIONS
from agent_pr_responder.worker.call_kind import WorkerCallKind
from agent_pr_responder.worker.prompt import WORKER_INSTRUCTIONS
from agent_pr_responder.worker.worker_request import WorkerRequest
from agent_pr_responder.worker.worker_response import WorkerResponse

if TYPE_CHECKING:
    from squadron.providers.base import AgentProvider
    from squadron.providers.profiles import ProviderProfile

logger = logging.getLogger(__name__)

AGENT_NAME = "agent-pr-responder-worker"
SENDER_NAME = "agent-pr-responder"
PERMISSION_MODE = "bypassPermissions"
CREDENTIAL_ADDITIONS: dict[str, object] = {"hooks": [], "mode": "client"}
READING_TOOLS = ("read_file", "list_files", "grep")
TOOLS_BY_KIND: dict[WorkerCallKind, tuple[str, ...]] = {
    WorkerCallKind.FIX: (*READING_TOOLS, "write_file", "edit_file", "bash"),
    WorkerCallKind.LIST: READING_TOOLS,
}
INSTRUCTIONS_BY_KIND: dict[WorkerCallKind, str] = {
    WorkerCallKind.FIX: WORKER_INSTRUCTIONS,
    WorkerCallKind.LIST: LIST_INSTRUCTIONS,
}
# With these the model has the listed tools and no others.
SUPPORTED_PROVIDER_TYPES = frozenset({"sdk"})
WATCHDOG_INTERVAL_SECONDS = 1.0
STDOUT_FD = 1
STDERR_FD = 2


@dataclass(frozen=True)
class LoadedProvider:
    """A Squadron profile and its provider; named here only (design D7)."""

    profile: ProviderProfile
    provider: AgentProvider


def load_provider(profile_name: str) -> LoadedProvider:
    """Look up the profile and its provider, as Squadron's composer does."""
    from squadron.providers.loader import ensure_provider_loaded
    from squadron.providers.profiles import get_profile
    from squadron.providers.registry import get_provider

    profile = get_profile(profile_name)
    ensure_provider_loaded(profile.provider)
    return LoadedProvider(profile=profile, provider=get_provider(profile.provider))


async def run_agent(
    request: WorkerRequest,
    worktree: Path,
    load_provider: Callable[[str], LoadedProvider],
) -> str:
    """Run the agent in `worktree` to its end and return its final prose message.

    Raises:
        WorkerError: the provider type is not supported, it has no tools, or
            the agent gave no prose message.
    """
    from squadron.core.models import (
        RATE_LIMIT_EVENT_TYPE,
        SDK_RESULT_TYPE,
        TOOL_RESULT_TYPE,
        TOOL_USE_TYPE,
        AgentConfig,
        Message,
        MessageType,
    )
    from squadron.providers.profiles import profile_credentials
    from squadron.tools import resolve_effective_tools

    non_prose = (
        SDK_RESULT_TYPE,
        TOOL_USE_TYPE,
        TOOL_RESULT_TYPE,
        RATE_LIMIT_EVENT_TYPE,
    )
    loaded = load_provider(request.profile)
    provider_type = loaded.profile.provider
    if provider_type not in SUPPORTED_PROVIDER_TYPES:
        raise WorkerError(f"provider type {provider_type!r} is not supported yet")
    tools, reason = resolve_effective_tools(
        list(TOOLS_BY_KIND[request.kind]), model_allows_tools=True, suppressed=False
    )
    if reason is not None or not tools:
        raise WorkerError(
            f"the worker would have no tools (profile {request.profile!r}: {reason})"
        )
    config = AgentConfig(
        name=AGENT_NAME,
        agent_type=provider_type,
        provider=provider_type,
        model=request.model,
        instructions=INSTRUCTIONS_BY_KIND[request.kind],
        use_default_system_prompt=True,
        base_url=loaded.profile.base_url,
        cwd=str(worktree),
        allowed_tools=tools,
        tools_suppressed_reason=reason,
        permission_mode=PERMISSION_MODE,
        setting_sources=[],
        credentials={**profile_credentials(loaded.profile), **CREDENTIAL_ADDITIONS},
    )
    agent = await loaded.provider.create_agent(config)
    final_message: str | None = None
    try:
        message = Message(
            sender=SENDER_NAME,
            recipients=[config.name],
            content=request.prompt,
            message_type=MessageType.chat,
        )
        async for response in agent.handle_message(message):
            if response.metadata.get("sdk_type") in non_prose:
                continue
            if response.content.strip():
                final_message = response.content
    finally:
        await agent.shutdown()
    if final_message is None:
        raise WorkerError("the worker gave no message")
    return final_message


def start_watchdog() -> None:
    """Kill this process group when the parent is gone (design D7)."""
    parent = os.getppid()

    def watch() -> None:
        while True:
            time.sleep(WATCHDOG_INTERVAL_SECONDS)
            if os.getppid() != parent:
                os.killpg(os.getpgrp(), signal.SIGKILL)

    threading.Thread(target=watch, name="parent-watchdog", daemon=True).start()


def main(load: Callable[[str], LoadedProvider] = load_provider) -> int:
    """Read the request, run the agent, write the response; return the exit code."""
    logging.basicConfig(stream=sys.stderr, level=logging.INFO)
    start_watchdog()
    result_fd = os.dup(STDOUT_FD)
    # Everything Squadron or the provider prints goes to stderr.
    os.dup2(STDERR_FD, STDOUT_FD)
    try:
        request = WorkerRequest.model_validate_json(
            sys.stdin.buffer.read().decode(TEXT_ENCODING)
        )
        final_message = asyncio.run(run_agent(request, Path.cwd(), load))
    except Exception:
        # Process boundary: the parent reads the exit code and stderr's end.
        logger.exception("the worker failed")
        return 1
    response = WorkerResponse(final_message=final_message)
    with os.fdopen(result_fd, "wb") as result:
        result.write(response.model_dump_json().encode(TEXT_ENCODING))
    return 0


if __name__ == "__main__":
    sys.exit(main())
