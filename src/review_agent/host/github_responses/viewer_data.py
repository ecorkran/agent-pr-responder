"""The `data` of the viewer query."""

from __future__ import annotations

from pydantic import BaseModel

from review_agent.host.github_responses.viewer import Viewer


class ViewerData(BaseModel):
    """`data { viewer }`."""

    viewer: Viewer
