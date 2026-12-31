"""Building an instance touches nothing (slice 110, part 1, Task 16)."""

from __future__ import annotations

from pathlib import Path

import pytest

from agent_pr_responder.errors import WorkspaceError
from agent_pr_responder.instance import Instance
from agent_pr_responder.target import PullRequestRef, clone_url
from tests.support.replaying_runner import failing_runner
from tests.support.round_helpers import fixed_clock


def test_building_an_instance_starts_no_command_and_needs_no_home(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("HOME")

    instance = Instance(failing_runner(), fixed_clock)

    with pytest.raises(WorkspaceError, match="HOME is not set"):
        instance.plain_workspace()


def test_the_configuration_need_not_exist(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))

    instance = Instance(failing_runner(), fixed_clock)

    assert instance.config_path.is_relative_to(tmp_path)
    assert not instance.config_path.exists()


def test_the_clone_url_names_the_pull_requests_host() -> None:
    ref = PullRequestRef("example.ghe.com", "owner", "name", 3)
    assert clone_url(ref) == "https://example.ghe.com/owner/name.git"
