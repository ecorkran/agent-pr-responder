"""The recorded host reads made into a pull request a round may start on."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.worker import WorkerCallKind
from agent_pr_responder.workspace import Worktree
from tests.support.config_text import REQUIRED_KEYS
from tests.support.gh import (
    comments_argv,
    pull_request_argv,
    result,
    reviews_argv,
    threads_argv,
    viewer_argv,
)
from tests.support.replaying_runner import ExpectedCall, load_fixture

URL = "https://github.com/cli/cli/pull/15081"
NUMBER = 15081
OPERATOR = "operator-login"
REVIEWER = "copilot-pull-request-reviewer"


def write_config(tmp_path: Path, setup: str | None = None) -> Path:
    """A section for cli/cli with the required keys and an optional setup line."""
    text = f'[repositories."github.com/cli/cli"]\nreviewers = ["{REVIEWER}"]\n'
    text += REQUIRED_KEYS
    if setup is not None:
        text += f"setup = {setup}\n"
    path = tmp_path / "config.toml"
    path.write_text(text, encoding="utf-8")
    return path


def open_pull_request(head_sha: str) -> str:
    """The recorded pull request, made open, the operator's, writable, at a head."""
    data = json.loads(load_fixture("pull-request.json"))
    node = data["data"]["repository"]["pullRequest"]
    node.update(
        state="OPEN",
        author={"__typename": "User", "login": OPERATOR},
        headRefOid=head_sha,
        headRepository={"viewerPermission": "WRITE"},
    )
    return json.dumps(data)


def empty_threads() -> str:
    """The recorded threads response with no threads."""
    data = json.loads(load_fixture("threads.json"))
    connection = data["data"]["repository"]["pullRequest"]["reviewThreads"]
    connection["nodes"] = []
    return json.dumps(data)


def host_calls(head_sha: str, threads: str | None = None) -> list[ExpectedCall]:
    """The reads of a dry round with findings, over the changed responses."""
    page = 100
    return [
        ExpectedCall(viewer_argv(), result(load_fixture("viewer.json"))),
        ExpectedCall(pull_request_argv(), result(open_pull_request(head_sha))),
        ExpectedCall(comments_argv(page), result(load_fixture("comments.json"))),
        ExpectedCall(reviews_argv(page), result(load_fixture("reviews.json"))),
        ExpectedCall(
            threads_argv(page), result(threads or load_fixture("threads.json"))
        ),
    ]


@dataclass
class RejectingWorker:
    """Answers `rejected` for every thread id the prompt lists."""

    prompts: list[str] = field(default_factory=list[str])
    interrupt: bool = False

    def call(
        self,
        prompt: str,
        worktree: Worktree,
        config: WorkerConfig,
        kind: WorkerCallKind,
    ) -> str:
        self.prompts.append(prompt)
        if self.interrupt:
            raise KeyboardInterrupt
        ids = re.findall(r"^Thread id: (\S+)$", prompt, re.MULTILINE)
        document = {
            "findings": {
                thread_id: {"verdict": "rejected", "reply": "Not a problem."}
                for thread_id in ids
            }
        }
        return f"```json\n{json.dumps(document)}\n```"
