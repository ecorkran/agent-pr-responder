"""Names shared by the worker user's modules."""

WORKER_USER_VARIABLE = "REVIEW_AGENT_WORKER_USER"
ROOT_UID = 0

# The one bound for the two children run as the worker user (design D6, D7).
WORKER_USER_CHILD_TIMEOUT_SECONDS = 30
END_PROCESSES_MODULE = "review_agent.worker_user.end_processes"
ACCESS_PROBE_MODULE = "review_agent.worker_user.access_probe"
