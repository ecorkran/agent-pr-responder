import pytest

from agent_pr_responder.errors import TargetError
from agent_pr_responder.target import PullRequestRef, parse_pull_request_url

EXPECTED = PullRequestRef("github.com", "cli", "cli", 15081)


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/cli/cli/pull/15081",
        "https://github.com/cli/cli/pull/15081/files",
        "https://github.com/cli/cli/pull/15081?w=1",
        "https://github.com/cli/cli/pull/15081#discussion_r4603268588",
        "https://github.com/cli/cli/pull/15081.diff",
    ],
)
def test_accepted(url: str) -> None:
    ref = parse_pull_request_url(url)
    assert ref == EXPECTED
    assert isinstance(ref.number, int)


def test_accepts_other_characters() -> None:
    ref = parse_pull_request_url("https://ghe.example-1.com/my_org/repo.name-2/pull/7")
    assert ref == PullRequestRef("ghe.example-1.com", "my_org", "repo.name-2", 7)


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/c@li/cli/pull/1",
        "https://github.com/cli/c li/pull/1",
        "https://-github.com/cli/cli/pull/1",
        "https://[x/pull/1",
        "http://github.com/cli/cli/pull/1",
        "https://github.com/cli/cli/issues/1",
        "https://github.com/cli/cli/pull/",
        "https://github.com/cli/cli/pull/x",
    ],
)
def test_rejected(url: str) -> None:
    with pytest.raises(TargetError, match="not a pull-request URL"):
        parse_pull_request_url(url)


@pytest.mark.parametrize(
    ("url", "part"),
    [
        ("https://github.com/./cli/pull/1", "owner"),
        ("https://github.com/../cli/pull/1", "owner"),
        ("https://github.com/cli/./pull/1", "repository"),
        ("https://github.com/cli/../pull/1", "repository"),
    ],
)
def test_dot_components_rejected(url: str, part: str) -> None:
    with pytest.raises(TargetError, match=f"{part} .* is not allowed"):
        parse_pull_request_url(url)


def test_name_holding_a_dot_parses() -> None:
    ref = parse_pull_request_url("https://github.com/a.b/c.d/pull/1")
    assert (ref.owner, ref.repository) == ("a.b", "c.d")
