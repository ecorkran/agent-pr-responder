"""The worker's answer for one finding."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from agent_review.round_record import Verdict


class FindingAnswer(BaseModel):
    """A verdict and the reply to post on the thread."""

    model_config = ConfigDict(extra="ignore")

    verdict: Verdict
    reply: str
