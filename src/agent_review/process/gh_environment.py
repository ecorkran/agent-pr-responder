"""The environment settings every `gh` run gets."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

GH_ENV_OVERRIDES: Mapping[str, str] = {
    "GH_PROMPT_DISABLED": "1",
    "GH_NO_UPDATE_NOTIFIER": "1",
    "NO_COLOR": "1",
}

# `gh` looks for its sign-ins in `GH_CONFIG_DIR`, then `XDG_CONFIG_HOME/gh`, then
# `HOME/.config/gh`; an empty variable counts as not set.
GH_CONFIG_DIR_VARIABLE = "GH_CONFIG_DIR"
XDG_CONFIG_HOME_VARIABLE = "XDG_CONFIG_HOME"
GH_DIRECTORY_NAME = "gh"


def gh_config_directories(env: Mapping[str, str]) -> list[Path]:
    """The `gh` directories the environment points at, outside the home's default."""
    directories: list[Path] = []
    if explicit := env.get(GH_CONFIG_DIR_VARIABLE):
        directories.append(Path(explicit))
    if xdg_config_home := env.get(XDG_CONFIG_HOME_VARIABLE):
        directories.append(Path(xdg_config_home) / GH_DIRECTORY_NAME)
    return directories
