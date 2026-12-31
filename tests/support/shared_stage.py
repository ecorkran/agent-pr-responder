"""A real `SharedInstance` over a fake host, for tests."""

from __future__ import annotations

import json
import os
import pwd
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

import pytest

from agent_pr_responder.process import CommandResult, OsUser, find_os_user
from agent_pr_responder.shared_instance import SharedInstance
from agent_pr_responder.worker_user.access_probe import (
    PathAccess,
    ProbeAnswer,
    ProbeRequest,
)
from agent_pr_responder.worker_user.constants import ACCESS_PROBE_MODULE
from tests.support.app_api import SLUG, AppApi
from tests.support.app_keys import write_key
from tests.support.gh import result
from tests.support.recording_runner import RecordingRunner
from tests.support.replaying_runner import RecordedCall
from tests.support.shared_text import MODEL_VARIABLE, shared_text

BOT = f"{SLUG}[bot]"
MODEL_KEY = "model-key-of-a-test"
STATE_DIRECTORY = "agent-pr-responder"


def current_user() -> OsUser:
    """The user the tests run as, who stands in for the worker user."""
    user = find_os_user(pwd.getpwuid(os.getuid()).pw_name)
    assert user is not None
    return user


@dataclass
class SharedRunner(RecordingRunner):
    """Answers `gh` and the worker user's children; runs git for real.

    `viewer` is the account the host knows the token by. The probe reaches the
    paths in `reachable` and nothing else that must be hidden.
    """

    viewer: str = BOT
    reachable: set[str] = field(default_factory=set[str])
    gh_error: str | None = None

    def __post_init__(self) -> None:
        self.as_user = self.answer_child

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
        run_as: OsUser | None = None,
    ) -> CommandResult:
        if argv[0] != "gh":
            return super().run(
                argv,
                timeout=timeout,
                env=env,
                cwd=cwd,
                stdin_text=stdin_text,
                run_as=run_as,
            )
        self.calls.append(
            RecordedCall(list(argv), timeout, None if env is None else dict(env))
        )
        if self.gh_error is not None:
            return result("", 1, self.gh_error)
        if "graphql" in argv:
            return result(json.dumps({"data": {"viewer": {"login": self.viewer}}}))
        return result(json.dumps({"id": 42}))

    def answer_child(self, call: RecordedCall) -> CommandResult:
        """The probe's answer, or that every process was ended."""
        if ACCESS_PROBE_MODULE not in call.argv:
            return result("")
        assert call.stdin_text is not None
        asked = ProbeRequest.model_validate_json(call.stdin_text).paths
        answer = ProbeAnswer(paths=[self._access(path) for path in asked])
        return result(answer.model_dump_json())

    def _access(self, path: str) -> PathAccess:
        is_state = Path(path).name in {STATE_DIRECTORY, "jobs"}
        return PathAccess(
            path=path,
            readable=path in self.reachable,
            writable=False,
            enterable=is_state,
            replaceable=False,
        )

    def gh_calls(self) -> list[RecordedCall]:
        """The calls whose program is `gh`."""
        return [call for call in self.calls if call.argv[0] == "gh"]


@dataclass
class SharedHome:
    """A home with a shared configuration, and what an instance there talks to."""

    home: Path
    runner: SharedRunner = field(default_factory=SharedRunner)
    api: AppApi = field(default_factory=AppApi)

    @property
    def config(self) -> Path:
        """The configuration file."""
        return self.home / ".config" / "agent-pr-responder" / "config.toml"

    @property
    def key_file(self) -> Path:
        """The app's private key."""
        return self.home / "app.pem"

    @property
    def state(self) -> Path:
        """The instance's state directory."""
        return self.home / "state" / STATE_DIRECTORY

    def configure(
        self, repositories: Mapping[str, int] | None = None, keys: str = ""
    ) -> None:
        """Write the configuration, whose key file is this home's."""
        text = shared_text(repositories, key_file=self.key_file, keys=keys)
        self.config.parent.mkdir(parents=True, exist_ok=True)
        self.config.write_text(text, encoding="utf-8")

    def now(self) -> datetime:
        """The time of the app's API."""
        return self.api.now

    def start(self, worker_user: OsUser | None = None) -> SharedInstance:
        """Start an instance with the user of the tests as its worker user."""
        return SharedInstance(
            self.runner, worker_user or current_user(), self.now, self.api.open
        )


def shared_home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> SharedHome:
    """A home that is configured, with its key and the model's variable set."""
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "state"))
    monkeypatch.setenv(MODEL_VARIABLE, MODEL_KEY)
    for name in ("GH_CONFIG_DIR", "XDG_CONFIG_HOME"):
        monkeypatch.delenv(name, raising=False)
    stage = SharedHome(tmp_path)
    write_key(stage.key_file)
    stage.configure()
    return stage
