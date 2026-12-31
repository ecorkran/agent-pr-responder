"""Read a GitHub App's private key (slice 110 design, D5)."""

from __future__ import annotations

import logging
import os
import stat
from dataclasses import dataclass, field
from pathlib import Path

from cryptography.exceptions import UnsupportedAlgorithm
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPrivateKey
from cryptography.hazmat.primitives.serialization import load_pem_private_key

from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.errors import ConfigError
from agent_pr_responder.process import SecretRegister
from agent_pr_responder.process.redacting_runner import MINIMUM_SECRET_CHARACTERS

logger = logging.getLogger(__name__)

ARMOR = "-----"
_OTHERS_ACCESS = stat.S_IRWXG | stat.S_IRWXO


@dataclass(frozen=True)
class AppKey:
    """The key an app signs with. Its text is never shown, also not by `repr`."""

    private_key: RSAPrivateKey = field(repr=False)
    # The lines of the file.
    lines: tuple[str, ...] = field(repr=False)

    def hide_in(self, secrets: SecretRegister, path: Path) -> None:
        """Have the key's text removed from what commands print.

        A line is looked for by itself, since output is seldom the whole file.
        The first and the last line are the same in every key, and what is left
        over on the line before the last can be too short to look for.
        """
        for line in self.lines:
            if not line.startswith(ARMOR) and len(line) >= MINIMUM_SECRET_CHARACTERS:
                secrets.add(line, str(path))


def read_app_key(path: Path) -> AppKey:
    """Read the private key in the PEM file at `path`.

    Raises:
        ConfigError: the file cannot be read, others may read or change it, or
            it holds no RSA private key without a password. The error names the
            path and nothing of the content.
    """
    try:
        with path.open("rb") as file:
            mode = os.fstat(file.fileno()).st_mode
            content = file.read()
    except OSError as error:
        logger.exception("cannot read the app's private key %s", path)
        raise ConfigError(
            f"cannot read the app's private key {path}: {error.strerror}"
        ) from error
    if mode & _OTHERS_ACCESS:
        raise ConfigError(
            f"the app's private key {path} is open to other users; "
            "allow only its owner (chmod 600)"
        )
    try:
        private_key = load_pem_private_key(content, password=None)
        lines = tuple(content.decode(TEXT_ENCODING).splitlines())
    except (ValueError, TypeError, UnsupportedAlgorithm):
        # The cause is left out: a decoding error carries the file's bytes.
        logger.error("cannot parse the app's private key %s", path)
        raise ConfigError(_not_a_key(path)) from None
    if not isinstance(private_key, RSAPrivateKey):
        raise ConfigError(_not_a_key(path))
    return AppKey(private_key, lines)


def _not_a_key(path: Path) -> str:
    return f"{path} is not an RSA private key without a password, in PEM form"
