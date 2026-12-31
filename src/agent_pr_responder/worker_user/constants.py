"""Names shared by the worker user's modules."""

WORKER_USER_VARIABLE = "AGENT_PR_RESPONDER_WORKER_USER"
ROOT_UID = 0

# The one bound for the two children run as the worker user (design D6, D7).
WORKER_USER_CHILD_TIMEOUT_SECONDS = 30
END_PROCESSES_MODULE = "agent_pr_responder.worker_user.end_processes"
REMOVE_OPEN_FILES_MODULE = "agent_pr_responder.worker_user.remove_open_files"
ACCESS_PROBE_MODULE = "agent_pr_responder.worker_user.access_probe"
