"""Write the list comment, creating it once (slice 110 design, D7)."""

from __future__ import annotations

from agent_pr_responder.host.port import HostPort
from agent_pr_responder.listing.list_context import ListContext
from agent_pr_responder.listing.list_record import ListRecord, ListState
from agent_pr_responder.listing.render_list import render_list


class ListWriter:
    """The one holder of the list comment during a run."""

    def __init__(self, host: HostPort, context: ListContext) -> None:
        """Start from the comment the context found, if any."""
        self._host = host
        self._context = context
        self._before = context.list_comment
        found = None if self._before is None else self._before.comment
        self._id = None if found is None else found.id
        self.url = None if found is None else found.url

    def write(self, record: ListRecord) -> None:
        """Put `record` into the comment.

        Raises:
            HostWriteError and the command errors: it was not written, or the
                host did not say so.
        """
        self._put(render_list(record))

    def put_back(self, started: ListRecord) -> None:
        """Undo the write of `started`: the review was not judged after all.

        The comment says what it said before, or that nothing was judged, and
        then names no review.

        Raises:
            As `write`.
        """
        if self._before is not None:
            self._put(self._before.comment.body)
            return
        update = {"state": ListState.DONE, "review_id": None}
        self.write(started.model_copy(update=update))

    def _put(self, body: str) -> None:
        ref = self._context.ref
        if self._id is not None:
            self._host.update_comment(ref, self._id, body)
            return
        comment = self._host.create_comment(ref, self._context.pull_request.id, body)
        self._id, self.url = comment.id, comment.url
