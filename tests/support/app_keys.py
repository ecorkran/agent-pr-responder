"""Private keys made for a test, never real ones."""

from __future__ import annotations

from functools import cache
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric import ec, rsa
from cryptography.hazmat.primitives.serialization import (
    BestAvailableEncryption,
    Encoding,
    KeySerializationEncryption,
    NoEncryption,
    PrivateFormat,
)


@cache
def rsa_key() -> rsa.RSAPrivateKey:
    """One key for all tests of a run, since making one is slow."""
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def pem(
    key: rsa.RSAPrivateKey | ec.EllipticCurvePrivateKey | None = None,
    password: bytes | None = None,
) -> bytes:
    """The key as GitHub hands it out, or protected by `password`."""
    encryption: KeySerializationEncryption = NoEncryption()
    if password is not None:
        encryption = BestAvailableEncryption(password)
    return (key or rsa_key()).private_bytes(
        Encoding.PEM, PrivateFormat.TraditionalOpenSSL, encryption
    )


def write_key(path: Path, content: bytes | None = None, mode: int = 0o600) -> Path:
    """Write a key file with `mode` and return its path."""
    path.write_bytes(pem() if content is None else content)
    path.chmod(mode)
    return path
