"""How many jobs were started per repository in a day (slice 110 design, D9)."""

from __future__ import annotations

import logging
from collections.abc import Callable
from datetime import datetime, timedelta
from enum import StrEnum
from pathlib import Path

from pydantic import AwareDatetime, BaseModel, ConfigDict, TypeAdapter, ValidationError

from agent_pr_responder.config import WorkerConfig
from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.errors import WorkLimitError
from agent_pr_responder.worker import Worker, WorkerCallKind
from agent_pr_responder.workspace import Worktree

logger = logging.getLogger(__name__)

STARTS_FILE = "work-starts.json"
TEMPORARY_SUFFIX = ".tmp"
COUNTED_PERIOD = timedelta(hours=24)


class JobKind(StrEnum):
    """What calls the model."""

    ROUND = "round"
    LIST = "list"


class WorkStart(BaseModel):
    """One job that called the model."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    repository: str
    url: str
    kind: JobKind
    started_at: AwareDatetime


_STARTS = TypeAdapter(list[WorkStart])


class WorkStarts:
    """The starts of the last 24 hours, in a file, so a restart keeps them.

    It is a counter only. What was done stands on the pull requests.
    """

    def __init__(self, state_dir: Path, now: Callable[[], datetime]) -> None:
        """Keep the file in `state_dir`; `now` gives the time, with a time zone."""
        self._path = state_dir / STARTS_FILE
        self._now = now

    def count(self, repository: str) -> int:
        """The jobs started for a repository's key in the last 24 hours.

        Raises:
            WorkLimitError: the file cannot be read.
        """
        return sum(start.repository == repository for start in self._recent())

    def add(self, repository: str, url: str, kind: JobKind) -> None:
        """Write down a start. The caller holds the run lock.

        Raises:
            WorkLimitError: the file cannot be read or written.
        """
        start = WorkStart(
            repository=repository, url=url, kind=kind, started_at=self._now()
        )
        content = _STARTS.dump_json([*self._recent(), start], indent=1)
        temporary = self._path.with_name(self._path.name + TEMPORARY_SUFFIX)
        try:
            temporary.touch(mode=0o600)
            temporary.write_bytes(content)
            # A run killed before this leaves the old file whole.
            temporary.replace(self._path)
        except OSError as error:
            logger.exception("cannot write %s", self._path)
            raise WorkLimitError(
                f"cannot write {self._path}, which counts the jobs of a day: {error}"
            ) from error

    def _recent(self) -> list[WorkStart]:
        """The starts that still count; none when there is no file."""
        try:
            starts = _STARTS.validate_json(self._path.read_text(TEXT_ENCODING))
        except FileNotFoundError:
            return []
        except (OSError, UnicodeDecodeError, ValidationError) as error:
            logger.exception("cannot read %s", self._path)
            raise WorkLimitError(
                f"cannot read {self._path}, which counts the jobs of a day, so none "
                "is started: delete it, and the count starts again"
            ) from error
        oldest = self._now() - COUNTED_PERIOD
        return [start for start in starts if start.started_at > oldest]


class CountingWorker:
    """A worker that writes its job down at the job's first call.

    One is made for each job. A job that fails before it calls the model uses
    nothing of the day.
    """

    def __init__(self, worker: Worker, count: Callable[[], None]) -> None:
        """Call `worker`, and `count` once before that."""
        self._worker = worker
        self._count = count
        self._counted = False

    def call(
        self,
        prompt: str,
        worktree: Worktree,
        config: WorkerConfig,
        kind: WorkerCallKind,
    ) -> str:
        """Count the job, unless it is, then call the worker.

        Raises:
            WorkLimitError: the job cannot be counted; the model is not called.
            WorkerError: the call failed.
        """
        if not self._counted:
            self._count()
            self._counted = True
        return self._worker.call(prompt, worktree, config, kind)
