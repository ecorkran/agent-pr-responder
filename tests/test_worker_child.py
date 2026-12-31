import asyncio
import json
import os
import signal
import subprocess
import sys
import time
from collections.abc import AsyncIterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pytest
from squadron.core.models import (
    RATE_LIMIT_EVENT_TYPE,
    SDK_RESULT_TYPE,
    TOOL_RESULT_TYPE,
    TOOL_USE_TYPE,
    AgentConfig,
    Message,
    MessageType,
)
from squadron.providers.base import AgentProvider
from squadron.providers.loader import ensure_provider_loaded
from squadron.providers.profiles import (
    ProviderProfile,
    get_profile,
    profile_credentials,
)
from squadron.providers.registry import get_provider
from squadron.tools import resolve_effective_tools

from agent_pr_responder.errors import WorkerError
from agent_pr_responder.listing.list_prompt import LIST_INSTRUCTIONS
from agent_pr_responder.worker import (
    WORKER_INSTRUCTIONS,
    WorkerCallKind,
    WorkerRequest,
    WorkerResponse,
    child,
)

HARNESS = Path(__file__).parent / "support" / "worker_child_harness.py"
REQUEST = WorkerRequest(
    kind=WorkerCallKind.FIX, profile="sdk", model="model-x", prompt="judge these"
)
GONE_BOUND_SECONDS = 8.0


@dataclass
class StubMessage:
    content: str
    metadata: dict[str, object] = field(default_factory=dict[str, object])


@dataclass
class StubAgent:
    messages: list[StubMessage]
    fail: bool = False
    shut_down: bool = False
    received: list[Any] = field(default_factory=list[Any])

    async def handle_message(self, message: Any) -> AsyncIterator[StubMessage]:
        self.received.append(message)
        for item in self.messages:
            yield item
        if self.fail:
            raise RuntimeError("stream broke")

    async def shutdown(self) -> None:
        self.shut_down = True


@dataclass
class StubProvider:
    agent: StubAgent
    configs: list[AgentConfig] = field(default_factory=list[AgentConfig])

    async def create_agent(self, config: AgentConfig) -> StubAgent:
        self.configs.append(config)
        return self.agent


def loader(provider: StubProvider, provider_type: str = "sdk") -> Any:
    def load(profile_name: str) -> child.LoadedProvider:
        profile = ProviderProfile(
            name=profile_name, provider=provider_type, base_url="https://base"
        )
        return child.LoadedProvider(profile=profile, provider=provider)  # type: ignore[arg-type]

    return load


def run(provider: StubProvider, provider_type: str = "sdk") -> str:
    return asyncio.run(
        child.run_agent(REQUEST, Path("/work/tree"), loader(provider, provider_type))
    )


def test_agent_config_holds_each_d7_value() -> None:
    provider = StubProvider(StubAgent([StubMessage("done")]))
    run(provider)
    (config,) = provider.configs
    assert config.name == child.AGENT_NAME
    assert (config.agent_type, config.provider) == ("sdk", "sdk")
    assert config.model == "model-x"
    assert config.cwd == "/work/tree"
    assert config.base_url == "https://base"
    assert config.use_default_system_prompt is True
    assert config.instructions == WORKER_INSTRUCTIONS
    assert config.setting_sources == []
    assert config.permission_mode == "bypassPermissions"
    assert config.credentials["hooks"] == []
    assert config.credentials["mode"] == "client"
    assert config.allowed_tools == [
        "read_file",
        "list_files",
        "grep",
        "write_file",
        "edit_file",
        "bash",
    ]
    assert config.tools_suppressed_reason is None
    (message,) = provider.agent.received
    assert message.content == "judge these"
    assert message.recipients == [child.AGENT_NAME]
    assert message.message_type is MessageType.chat


def test_a_call_that_judges_has_only_tools_that_read() -> None:
    provider = StubProvider(StubAgent([StubMessage("done")]))
    request = REQUEST.model_copy(update={"kind": WorkerCallKind.LIST})
    asyncio.run(child.run_agent(request, Path("/work/tree"), loader(provider)))
    (config,) = provider.configs
    assert config.allowed_tools == ["read_file", "list_files", "grep"]
    assert config.instructions == LIST_INSTRUCTIONS


def test_final_message_is_last_non_blank_prose() -> None:
    messages = [
        StubMessage("first prose"),
        StubMessage("the answer"),
        StubMessage("tool call", {"sdk_type": TOOL_USE_TYPE}),
        StubMessage("tool output", {"sdk_type": TOOL_RESULT_TYPE}),
        StubMessage("   \n"),
        StubMessage("Rate limit status: allowed", {"sdk_type": RATE_LIMIT_EVENT_TYPE}),
        StubMessage("the answer again", {"sdk_type": SDK_RESULT_TYPE}),
    ]
    assert run(StubProvider(StubAgent(messages))) == "the answer"


def test_no_prose_message_raises() -> None:
    with pytest.raises(WorkerError, match="no message"):
        run(StubProvider(StubAgent([StubMessage(" ")])))


def test_shutdown_called_when_the_stream_raises() -> None:
    agent = StubAgent([StubMessage("partial")], fail=True)
    with pytest.raises(RuntimeError, match="stream broke"):
        run(StubProvider(agent))
    assert agent.shut_down


def test_unsupported_provider_type_raises() -> None:
    with pytest.raises(WorkerError, match="'openai' is not supported"):
        run(StubProvider(StubAgent([])), provider_type="openai")


def test_emptied_tool_list_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(child.TOOLS_BY_KIND, WorkerCallKind.FIX, ())
    with pytest.raises(WorkerError, match="no tools"):
        run(StubProvider(StubAgent([])))


def test_main_reads_non_ascii_prompt_from_stdin(tmp_path: Path) -> None:
    request = WorkerRequest(
        kind=WorkerCallKind.FIX, profile="sdk", model="m", prompt="héllo → wörld"
    )
    completed = subprocess.run(
        [sys.executable, str(HARNESS), "echo"],
        input=request.model_dump_json().encode("utf-8"),
        capture_output=True,
        cwd=tmp_path,
        check=True,
    )
    response = WorkerResponse.model_validate_json(completed.stdout.decode("utf-8"))
    assert response.final_message == "echo: héllo → wörld"


def test_main_exits_1_on_a_bad_request(tmp_path: Path) -> None:
    completed = subprocess.run(
        [sys.executable, str(HARNESS), "echo"],
        input=b"not json",
        capture_output=True,
        cwd=tmp_path,
    )
    assert completed.returncode == 1
    assert completed.stdout == b""
    assert b"the worker failed" in completed.stderr


PARENT = """
import subprocess, sys, time
child = subprocess.Popen(
    [sys.executable, sys.argv[1], "hang"],
    stdin=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True,
)
child.stdin.write(sys.argv[2].encode()); child.stdin.close()
child.stderr.readline()
print(child.pid, flush=True)
time.sleep(3600)
"""


def test_child_ends_when_its_parent_is_killed() -> None:
    parent = subprocess.Popen(
        [sys.executable, "-c", PARENT, str(HARNESS), REQUEST.model_dump_json()],
        stdout=subprocess.PIPE,
        text=True,
    )
    assert parent.stdout is not None
    child_pid = int(parent.stdout.readline())
    parent.kill()
    parent.wait()
    deadline = time.monotonic() + GONE_BOUND_SECONDS
    try:
        while time.monotonic() < deadline:
            try:
                os.killpg(child_pid, 0)
            except (ProcessLookupError, PermissionError):
                # The group is gone (macOS reports a group of zombies as EPERM).
                return
            time.sleep(0.1)
        pytest.fail(f"the child's group {child_pid} outlived its parent")
    finally:
        try:
            os.killpg(child_pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            # Already gone: the expected outcome.
            pass


def test_importing_child_loads_no_squadron() -> None:
    code = (
        "import sys, agent_pr_responder.worker.child\n"
        "print(sorted(m for m in sys.modules if m.split('.')[0] == 'squadron'))\n"
    )
    completed = subprocess.run(
        [sys.executable, "-I", "-c", code], capture_output=True, text=True, check=True
    )
    assert completed.stdout.strip() == "[]"


def test_every_squadron_name_the_child_uses_exists() -> None:
    names: list[object] = [
        RATE_LIMIT_EVENT_TYPE,
        SDK_RESULT_TYPE,
        TOOL_RESULT_TYPE,
        TOOL_USE_TYPE,
        AgentConfig,
        Message,
        MessageType.chat,
        AgentProvider,
        ensure_provider_loaded,
        ProviderProfile,
        get_profile,
        profile_credentials,
        get_provider,
        resolve_effective_tools,
    ]
    assert all(name is not None for name in names)
    assert json.dumps(SDK_RESULT_TYPE) == '"result"'
