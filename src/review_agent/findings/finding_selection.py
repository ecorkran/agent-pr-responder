"""The result of selecting findings."""

from __future__ import annotations

from dataclasses import dataclass

from review_agent.findings.finding import Finding
from review_agent.host.port import ReviewThread


@dataclass(frozen=True)
class FindingSelection:
    """The findings, and the unresolved threads left out."""

    findings: tuple[Finding, ...]
    excluded: tuple[ReviewThread, ...]
