"""Tests for reading Squadron's thread marker (slice 108 design, D1)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from squadron.review.pr_markers import thread_marker

from agent_pr_responder.squadron_marker import is_squadron_comment, pull_request_key
from agent_pr_responder.target import PullRequestRef

THREADS_FIXTURE = Path(__file__).parent / "fixtures/github/squadron-threads.json"
REF = PullRequestRef("github.com", "acme", "widgets", 83)
SHA = "b67cf55495f01bc2da843d8f96c767a11770e330"
KEY = "github.com/acme/widgets#83"
CONTRACT_LINE = f"<!-- squadron-finding: {KEY} sha={SHA} id=966b6656e9a7 -->"


@pytest.mark.parametrize(
    "body",
    [
        CONTRACT_LINE,
        CONTRACT_LINE + "\n**[fail]** text",
        f"<!-- squadron-finding:   {KEY}   sha={SHA}    id=9   -->",
        f"<!-- squadron-finding: {KEY} sha={SHA} id=9 extra=1 -->",
        CONTRACT_LINE + "\r\nbody",
        "  " + CONTRACT_LINE,
        CONTRACT_LINE.replace(KEY, "GitHub.com/ACME/Widgets#83"),
    ],
)
def test_marker_is_recognized(body: str) -> None:
    assert is_squadron_comment(body, REF)


@pytest.mark.parametrize(
    "body",
    [
        "",
        "Fixture reply.",
        f"<!-- squadron-finding: {KEY} id=9 -->",
        f"<!-- squadron-finding: {KEY} sha={SHA} -->",
        f"<!-- squadron-finding: {KEY} sha= id=9 -->",
        f"<!-- squadron-finding: {KEY} sha={SHA} id= -->",
        "<!-- squadron-finding: -->",
        "text\n" + CONTRACT_LINE,
        f"<!-- squadron-review: {KEY} sha={SHA} id=9 -->",
        f"<!-- squadron-reviewed: {KEY} sha={SHA} id=9 -->",
    ],
)
def test_other_text_is_not_a_marker(body: str) -> None:
    assert not is_squadron_comment(body, REF)


def test_pull_request_number_is_compared_whole() -> None:
    body = CONTRACT_LINE.replace("#83", "#42")

    four = PullRequestRef("github.com", "acme", "widgets", 4)

    assert not is_squadron_comment(body, four)


def test_line_built_by_squadron_is_recognized() -> None:
    line = thread_marker(pull_request_key(REF), SHA, "966b6656e9a7")

    assert is_squadron_comment(line, REF)


def test_recorded_thread_comment_is_recognized() -> None:
    data = json.loads(THREADS_FIXTURE.read_text())
    nodes = data["data"]["repository"]["pullRequest"]["reviewThreads"]["nodes"]
    bodies = [node["comments"]["nodes"][0]["body"] for node in nodes]
    marked = next(body for body in bodies if body.startswith("<!--"))
    number = int(marked.split("\n")[0].split("#")[1].split()[0])
    ref = PullRequestRef("github.com", "example-owner", "example-repo-1", number)

    assert is_squadron_comment(marked, ref)
    assert not is_squadron_comment("Fixture reply.", ref)
