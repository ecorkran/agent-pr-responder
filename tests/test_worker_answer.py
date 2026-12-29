import json
from pathlib import Path

import pytest

from agent_pr_responder.worker import WorkerAnswer, read_answer, validate_answer
from tests.support.findings import finding

FIXTURE = Path(__file__).parent / "fixtures" / "worker" / "final-message.txt"
FINDINGS = [finding("T1"), finding("T2")]
VALID = {
    "findings": {
        "T1": {"verdict": "fixed", "reply": "Fixed the division."},
        "T2": {"verdict": "rejected", "reply": "The name is intended."},
    }
}
DOCUMENT = json.dumps(VALID)


def test_recorded_final_message_reads_as_valid() -> None:
    message = FIXTURE.read_text(encoding="utf-8")
    reading = read_answer(message, [finding("PRRT_scratch_1")], changed=True)
    assert reading.valid, reading.reasons
    assert reading.answer is not None
    assert reading.answer.findings["PRRT_scratch_1"].verdict == "fixed"


def fenced(body: str, info: str = "json") -> str:
    return f"```{info}\n{body}\n```"


WRONG = json.dumps({"findings": {"T1": {"verdict": "maybe", "reply": "x"}}})
WITH_EXTRA = json.dumps(
    {
        "summary": "done",
        "findings": {
            "T1": {"verdict": "fixed", "reply": "Fixed.", "confidence": 1},
            "T2": {"verdict": "rejected", "reply": "No."},
        },
    }
)


@pytest.mark.parametrize(
    "message",
    [
        fenced(DOCUMENT),
        f"Done.\n\n{fenced(DOCUMENT)}\n\nAfter the JSON: {fenced('print(1)', 'py')}",
        fenced(DOCUMENT, "jsonc title=answer"),
        f"{fenced(DOCUMENT)}\nThen a second try:\n{fenced(WRONG)}",
        f"I fixed it. Here it is: {DOCUMENT} That is all.",
        fenced(WITH_EXTRA),
        f"~~~\n{DOCUMENT}\n~~~",
    ],
    ids=[
        "one block",
        "block after the json",
        "unusual info string",
        "only the first of two blocks valid",
        "no fence",
        "unknown keys",
        "tilde fence",
    ],
)
def test_each_way_of_finding_the_document(message: str) -> None:
    reading = read_answer(message, FINDINGS, changed=True)
    assert reading.valid, reading.reasons


def test_findings_key_is_not_a_thread_id() -> None:
    reading = read_answer(fenced(DOCUMENT), FINDINGS, changed=True)
    assert reading.answer is not None
    assert set(reading.answer.findings) == {"T1", "T2"}


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("No JSON here at all.", "holds no JSON"),
        (fenced("{not json"), "Invalid JSON"),
        (fenced(WRONG), "verdict"),
    ],
)
def test_nothing_parses(message: str, expected: str) -> None:
    reading = read_answer(message, FINDINGS, changed=True)
    assert reading.answer is None
    assert not reading.valid
    assert expected in reading.reasons[0]


def answer(**entries: tuple[str, str]) -> WorkerAnswer:
    return WorkerAnswer.model_validate(
        {
            "findings": {
                key: {"verdict": verdict, "reply": reply}
                for key, (verdict, reply) in entries.items()
            }
        }
    )


@pytest.mark.parametrize(
    ("document", "changed", "expected"),
    [
        (answer(T1=("fixed", "ok")), True, "no entry for thread T2"),
        (
            answer(T1=("fixed", "ok"), T2=("rejected", "no"), T9=("rejected", "x")),
            True,
            "T9, which is not a finding",
        ),
        (answer(T1=("fixed", "  \n"), T2=("rejected", "no")), True, "reply for T1"),
        (answer(T1=("fixed", "ok"), T2=("rejected", "no")), False, "did not change"),
        (answer(T1=("rejected", "ok"), T2=("needs_person", "?")), True, "no verdict"),
        (
            answer(
                T1=("fixed", "ok\n<!-- squadron-finding: x -->"),
                T2=("rejected", "no"),
            ),
            True,
            "reply for T1 holds the marker",
        ),
    ],
    ids=[
        "missing",
        "unknown",
        "empty reply",
        "fixed without change",
        "change unfixed",
        "marker",
    ],
)
def test_each_validation_reason(
    document: WorkerAnswer, changed: bool, expected: str
) -> None:
    reasons = validate_answer(document, FINDINGS, changed)
    assert len(reasons) == 1, reasons
    assert expected in reasons[0]


def test_valid_answer_has_no_reasons() -> None:
    document = answer(T1=("rejected", "no"), T2=("needs_person", "ask"))
    assert validate_answer(document, FINDINGS, changed=False) == []
