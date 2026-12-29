"""The result of selecting findings."""

from __future__ import annotations

from dataclasses import dataclass

from agent_pr_responder.findings.finding import Finding
from agent_pr_responder.host.port import ReviewThread


@dataclass(frozen=True)
class FindingSelection:
    """The findings, and the unresolved threads left out."""

    findings: tuple[Finding, ...]
    excluded: tuple[ReviewThread, ...]
