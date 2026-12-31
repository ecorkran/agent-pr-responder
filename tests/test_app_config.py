"""The `[app]` table (slice 110 design, D1 and D5)."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from agent_pr_responder.config import AppConfig

VALID = {
    "host": "github.com",
    "slug": "example-app",
    "client_id": "Iv0.example",
    "private_key_file": "/keys/app.pem",
}


@pytest.mark.parametrize(
    ("written", "read"),
    [("GitHub.com", "github.com"), ("Example.GHE.com", "example.ghe.com")],
)
def test_host_is_lowercased(written: str, read: str) -> None:
    assert AppConfig.model_validate({**VALID, "host": written}).host == read


@pytest.mark.parametrize(
    ("key", "value", "message"),
    [
        ("host", "github.example.com", "must be github.com or end in .ghe.com"),
        ("host", ".ghe.com", "must be github.com or end in .ghe.com"),
        ("host", "evil.com/x.ghe.com", "must be github.com or end in .ghe.com"),
        ("host", "example.org#.ghe.com", "must be github.com or end in .ghe.com"),
        ("host", "example.org?.ghe.com", "must be github.com or end in .ghe.com"),
        ("host", "me@example.org:1.ghe.com", "must be github.com or end in"),
        ("slug", "example-app[bot]", "leave out [bot]"),
        ("slug", "example app", "no whitespace"),
        ("slug", "", "at least 1 character"),
        ("client_id", "", "at least 1 character"),
        ("private_key_file", "app.pem", "must be an absolute path"),
        ("other", "x", "not permitted"),
    ],
)
def test_wrong_value_names_its_key(key: str, value: str, message: str) -> None:
    with pytest.raises(ValidationError) as caught:
        AppConfig.model_validate({**VALID, key: value})
    (detail,) = caught.value.errors()
    assert detail["loc"] == (key,)
    assert message in detail["msg"]


@pytest.mark.parametrize("key", list(VALID))
def test_every_key_is_required(key: str) -> None:
    with pytest.raises(ValidationError, match=key):
        AppConfig.model_validate({k: v for k, v in VALID.items() if k != key})
