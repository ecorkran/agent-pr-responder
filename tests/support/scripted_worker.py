"""A Worker that edits the real worktree and returns scripted messages."""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.worker import WorkerCallKind
from agent_pr_responder.workspace import Worktree

Edit = Callable[[Path], None]


@dataclass(frozen=True)
class Step:
    """One call: an edit to make in the worktree, then the message or the error."""

    message: str = ""
    edit: Edit | None = None
    raises: BaseException | None = None


@dataclass
class ScriptedWorker:
    """Plays its steps in order and records each prompt, model and kind."""

    steps: list[Step]
    prompts: list[str] = field(default_factory=list[str])
    models: list[str] = field(default_factory=list[str])
    kinds: list[WorkerCallKind] = field(default_factory=list[WorkerCallKind])

    def call(
        self,
        prompt: str,
        worktree: Worktree,
        config: WorkerConfig,
        kind: WorkerCallKind,
    ) -> str:
        self.prompts.append(prompt)
        self.models.append(config.model)
        self.kinds.append(kind)
        if len(self.prompts) > len(self.steps):
            raise AssertionError(f"unexpected worker call {len(self.prompts)}")
        step = self.steps[len(self.prompts) - 1]
        if step.edit is not None:
            step.edit(worktree.path)
        if step.raises is not None:
            raise step.raises
        return step.message


def answer_message(**entries: tuple[str, str]) -> str:
    """A final message holding a fenced answer for these thread ids."""
    document = {
        "findings": {
            thread_id: {"verdict": verdict, "reply": reply}
            for thread_id, (verdict, reply) in entries.items()
        }
    }
    return f"Done.\n\n```json\n{json.dumps(document)}\n```"


def write(name: str, text: str) -> Edit:
    """An edit writing `text` to `name` in the worktree."""

    def edit(path: Path) -> None:
        (path / name).write_text(text, encoding="utf-8")

    return edit
