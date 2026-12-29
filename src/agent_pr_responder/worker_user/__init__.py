"""The unprivileged user that runs what the worktree holds.

`check_worker_isolation` and `end_worker_processes` are imported from their
modules, not here: importing them here would import the child modules, and
`python -m` of a child would then warn on its stderr.
"""

from agent_pr_responder.worker_user.constants import WORKER_USER_VARIABLE
from agent_pr_responder.worker_user.resolve import resolve_worker_user

__all__ = ["WORKER_USER_VARIABLE", "resolve_worker_user"]
