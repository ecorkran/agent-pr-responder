"""Run the worker child's `main` with a stub provider, in a real process.

Usage: python worker_child_harness.py echo|hang
`echo` answers with the prompt it received; `hang` never answers.
"""

from __future__ import annotations

import asyncio
import sys
from collections.abc import AsyncIterator
from dataclasses import dataclass, field

from squadron.core.models import Message
from squadron.providers.profiles import ProviderProfile

from agent_pr_responder.worker import child

MODE = sys.argv[1]


@dataclass
class StubMessage:
    content: str
    metadata: dict[str, object] = field(default_factory=dict[str, object])


class StubAgent:
    async def handle_message(self, message: Message) -> AsyncIterator[StubMessage]:
        if MODE == "hang":
            print("hanging", file=sys.stderr, flush=True)
            await asyncio.sleep(3600)
        yield StubMessage(f"echo: {message.content}")

    async def shutdown(self) -> None:
        return None


class StubProvider:
    async def create_agent(self, config: object) -> StubAgent:
        return StubAgent()


def stub_load(profile_name: str) -> child.LoadedProvider:
    profile = ProviderProfile(name=profile_name, provider="sdk")
    return child.LoadedProvider(profile=profile, provider=StubProvider())  # type: ignore[arg-type]


if __name__ == "__main__":
    sys.exit(child.main(stub_load))
