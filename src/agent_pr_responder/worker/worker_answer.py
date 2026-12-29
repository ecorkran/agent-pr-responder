"""The worker's whole answer document (design D6)."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from agent_pr_responder.worker.finding_answer import FindingAnswer


class WorkerAnswer(BaseModel):
    """`{"findings": {thread id: {"verdict": ..., "reply": ...}}}`."""

    model_config = ConfigDict(extra="ignore")

    findings: dict[str, FindingAnswer]
