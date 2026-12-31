"""The `app` table of the configuration file (slice 110 design, D1 and D5)."""

from __future__ import annotations

import re
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field, field_validator

from agent_pr_responder.logins import BOT_SUFFIX

GITHUB_HOST = "github.com"
ENTERPRISE_HOST_SUFFIX = ".ghe.com"
# One name and nothing else: the host becomes part of the address that the signed
# key is sent to.
_ENTERPRISE_HOST = re.compile(r"[a-z0-9-]+" + re.escape(ENTERPRISE_HOST_SUFFIX))


class AppConfig(BaseModel):
    """The GitHub App a shared instance signs in as."""

    model_config = ConfigDict(extra="forbid")

    host: str
    # The name in the app's address, which GraphQL gives as an author's login.
    slug: str = Field(min_length=1)
    client_id: str = Field(min_length=1)
    private_key_file: Path

    @field_validator("host")
    @classmethod
    def _check_host(cls, host: str) -> str:
        lowered = host.lower()
        if lowered != GITHUB_HOST and not _ENTERPRISE_HOST.fullmatch(lowered):
            raise ValueError(
                f"must be {GITHUB_HOST} or end in {ENTERPRISE_HOST_SUFFIX}"
            )
        return lowered

    @field_validator("slug")
    @classmethod
    def _check_slug(cls, slug: str) -> str:
        if slug.lower().endswith(BOT_SUFFIX):
            raise ValueError(f"leave out {BOT_SUFFIX}")
        if any(character.isspace() for character in slug):
            raise ValueError("must hold no whitespace")
        return slug

    @field_validator("private_key_file")
    @classmethod
    def _check_key_path(cls, path: Path) -> Path:
        # A relative path would depend on where the instance was started.
        if not path.is_absolute():
            raise ValueError("must be an absolute path")
        return path
