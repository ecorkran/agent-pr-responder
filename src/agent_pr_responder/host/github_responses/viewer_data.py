"""The `data` of the viewer query."""

from __future__ import annotations

from pydantic import BaseModel

from agent_pr_responder.host.github_responses.viewer import Viewer


class ViewerData(BaseModel):
    """`data { viewer }`."""

    viewer: Viewer
