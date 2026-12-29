"""Where the configuration file lives."""

from __future__ import annotations

from pathlib import Path


def config_path() -> Path:
    """Return the path of the configuration file."""
    return Path.home() / ".config" / "agent-pr-responder" / "config.toml"
