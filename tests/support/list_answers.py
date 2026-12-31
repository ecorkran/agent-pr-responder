"""The answer of a worker that only judges, for a script."""

from __future__ import annotations

import json

from tests.support.scripted_worker import Step


def list_step(**verdicts: str) -> Step:
    """One call that gives these verdicts and changes nothing."""
    findings = {
        thread_id: {
            "verdict": verdict,
            "explanation": f"Why {thread_id}.",
            "suggestion": f"Change {thread_id}." if verdict == "real" else None,
        }
        for thread_id, verdict in verdicts.items()
    }
    return Step(f"```json\n{json.dumps({'findings': findings})}\n```")
