"""The whole round record."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, field_validator

from agent_pr_responder.round_record.round import Round

SCHEMA_VERSION = 1


class RoundRecord(BaseModel):
    """Every round on one pull request, oldest first."""

    model_config = ConfigDict(extra="ignore")

    schema_version: int
    rounds: list[Round]

    @field_validator("schema_version")
    @classmethod
    def _check_version(cls, version: int) -> int:
        if version != SCHEMA_VERSION:
            raise ValueError(f"schema_version must be {SCHEMA_VERSION}")
        return version
