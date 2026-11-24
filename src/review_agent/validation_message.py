"""Describe a Pydantic validation error on one line."""

from __future__ import annotations

from pydantic import ValidationError


def describe_validation_error(error: ValidationError) -> str:
    """Return each failing location and message, joined on one line."""
    return "; ".join(
        f"{'.'.join(str(part) for part in detail['loc']) or '(root)'}: {detail['msg']}"
        for detail in error.errors()
    )
