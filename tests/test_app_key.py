"""Reading a GitHub App's private key (slice 110 design, D5)."""

from __future__ import annotations

import traceback
from pathlib import Path

import pytest
from cryptography.hazmat.primitives.asymmetric import ec

from agent_pr_responder.errors import ConfigError
from agent_pr_responder.host.app_key import read_app_key
from tests.support.app_keys import pem, rsa_key, write_key


def test_reads_a_key(tmp_path: Path) -> None:
    key = read_app_key(write_key(tmp_path / "app.pem"))
    assert key.private_key.private_numbers() == rsa_key().private_numbers()
    assert list(key.lines) == pem().decode().splitlines()


def test_a_key_does_not_show_itself(tmp_path: Path) -> None:
    key = read_app_key(write_key(tmp_path / "app.pem"))
    assert not any(line in repr(key) for line in key.lines)


def test_missing_file_is_named(tmp_path: Path) -> None:
    path = tmp_path / "missing.pem"
    with pytest.raises(ConfigError, match="missing.pem"):
        read_app_key(path)


@pytest.mark.parametrize("mode", [0o640, 0o604, 0o620, 0o602])
def test_key_open_to_others_is_refused(tmp_path: Path, mode: int) -> None:
    path = write_key(tmp_path / "app.pem", mode=mode)
    with pytest.raises(ConfigError, match="open to other users") as caught:
        read_app_key(path)
    assert str(path) in str(caught.value)


CUT_KEY = b"\n".join(pem().splitlines()[:-4] + pem().splitlines()[-1:])


@pytest.mark.parametrize(
    "content",
    [
        pytest.param(b"", id="empty"),
        pytest.param(b"not a key", id="text"),
        pytest.param(CUT_KEY, id="cut"),
        pytest.param(pem() + b"\xff\xfe", id="not UTF-8"),
        pytest.param(pem(password=b"secret"), id="password"),
        pytest.param(pem(ec.generate_private_key(ec.SECP256R1())), id="not RSA"),
    ],
)
def test_no_key_is_refused_without_its_content(
    tmp_path: Path, content: bytes, caplog: pytest.LogCaptureFixture
) -> None:
    path = write_key(tmp_path / "app.pem", content)
    with pytest.raises(ConfigError, match="is not an RSA private key") as caught:
        read_app_key(path)
    shown = "".join(traceback.format_exception(caught.value)) + caplog.text
    assert str(path) in shown
    for line in content.decode(errors="replace").splitlines():
        assert not line or line not in shown
