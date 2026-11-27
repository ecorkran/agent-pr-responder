"""The worker: a model in a child process that judges and fixes findings.

Imports neither `child` nor Squadron nor Typer.
"""

from review_agent.worker.process_worker import ProcessWorker
from review_agent.worker.prompt import WORKER_INSTRUCTIONS
from review_agent.worker.worker import Worker
from review_agent.worker.worker_request import WorkerRequest
from review_agent.worker.worker_response import WorkerResponse

__all__ = [
    "WORKER_INSTRUCTIONS",
    "ProcessWorker",
    "Worker",
    "WorkerRequest",
    "WorkerResponse",
]
