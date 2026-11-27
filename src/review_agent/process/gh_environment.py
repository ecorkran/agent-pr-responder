"""The environment settings every `gh` run gets."""

from __future__ import annotations

from collections.abc import Mapping

GH_ENV_OVERRIDES: Mapping[str, str] = {
    "GH_PROMPT_DISABLED": "1",
    "GH_NO_UPDATE_NOTIFIER": "1",
    "NO_COLOR": "1",
}
