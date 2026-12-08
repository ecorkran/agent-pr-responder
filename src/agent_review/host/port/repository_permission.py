"""The permission the operator has on a repository."""

from __future__ import annotations

from enum import StrEnum


class RepositoryPermission(StrEnum):
    """GitHub's `RepositoryPermission` values."""

    ADMIN = "ADMIN"
    MAINTAIN = "MAINTAIN"
    WRITE = "WRITE"
    TRIAGE = "TRIAGE"
    READ = "READ"
