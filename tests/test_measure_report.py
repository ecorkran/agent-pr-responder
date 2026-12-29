"""The text `report` prints."""

from pathlib import Path

from agent_pr_responder.config import MERGE_METHOD_KEY
from agent_pr_responder.errors import RoundRecordError
from agent_pr_responder.measure import Measure
from agent_pr_responder.measure_report import NOTHING_REVIEWED, render_measure_report

CONFIG = Path("/home/operator/.config/agent-pr-responder/config.toml")
URL = "https://github.com/o/r/pull/1"


def measure(
    *,
    counts: tuple[int, int, int, int, int] = (0, 0, 0, 0, 0),
    handed: tuple[tuple[str, str], ...] = (),
    unreadable: tuple[tuple[str, RoundRecordError], ...] = (),
    sections: tuple[str, ...] = (),
) -> Measure:
    return Measure(*counts, handed, unreadable, sections)


def test_the_counts_and_the_share() -> None:
    text = render_measure_report(measure(counts=(2, 1, 4, 1, 2)), CONFIG)
    assert text.splitlines()[:7] == [
        "Reviewed      10",
        "Handed        2",
        "Ended outside 1",
        "Ready         1",
        "Merged        4",
        "In loop       2",
        "Share         30.0%  (3 of 10 reached a person)",
    ]


def test_nothing_reviewed_prints_zero_counts_and_no_share() -> None:
    text = render_measure_report(measure(), CONFIG)
    assert "Reviewed      0" in text
    assert f"Share         {NOTHING_REVIEWED}" in text
    assert "%" not in text


def test_a_handed_pull_request_gets_a_line_with_its_reason() -> None:
    text = render_measure_report(
        measure(counts=(1, 0, 0, 0, 0), handed=((URL, "a check failed"),)), CONFIG
    )
    assert f"Handed to a person:\n  {URL}  a check failed\n" in text


def test_an_unreadable_record_gets_a_line_with_its_error() -> None:
    error = RoundRecordError("round record x is not valid")
    text = render_measure_report(measure(unreadable=((URL, error),)), CONFIG)
    assert f"Unreadable round records:\n  {URL}  round record x is not valid" in text


def test_each_section_without_merge_method_gets_the_hint() -> None:
    text = render_measure_report(measure(sections=("github.com/o/r",)), CONFIG)
    assert MERGE_METHOD_KEY in text
    assert '[repositories."github.com/o/r"]' in text
    assert str(CONFIG) in text


def test_no_hint_when_every_section_merges() -> None:
    assert MERGE_METHOD_KEY not in render_measure_report(measure(), CONFIG)


def test_a_reason_is_escaped() -> None:
    text = render_measure_report(
        measure(counts=(1, 0, 0, 0, 0), handed=((URL, "bad\x1b[31mred"),)), CONFIG
    )
    assert "\x1b" not in text
