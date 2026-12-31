"""What a test puts on one recording host, and reads back from it."""

from __future__ import annotations

from agent_pr_responder.host.port import PullRequestComment, SubmittedReview
from agent_pr_responder.round_record import (
    SCHEMA_VERSION,
    Round,
    RoundRecord,
    find_round_record,
    render_round_record,
)
from tests.support.findings import CREATED_AT
from tests.support.recording_host import RecordingHost
from tests.support.round_helpers import NOW, open_thread
from tests.support.scripted_worker import ScriptedWorker, Step, answer_message, write

REVIEWER = "reviewer"
REVIEW_ID = "PRR_1"


def add_review(
    host: RecordingHost,
    review_id: str = REVIEW_ID,
    author: str = REVIEWER,
    first_comment_body: str | None = None,
) -> None:
    """Add a submitted review; each is later than the ones before it."""
    submitted = NOW.replace(hour=len(host.reviews))
    host.reviews.append(
        SubmittedReview(review_id, author, submitted, first_comment_body)
    )


def answer_threads(
    host: RecordingHost, worker: ScriptedWorker, verdicts: dict[str, str]
) -> None:
    """Open a thread per finding and script the worker's one valid answer."""
    host.threads += [open_thread(thread_id) for thread_id in verdicts]
    entries = {key: (value, f"On {key}.") for key, value in verdicts.items()}
    edit = write("file.txt", "two\n") if "fixed" in verdicts.values() else None
    worker.steps.append(Step(answer_message(**entries), edit))


def seed_record(host: RecordingHost, *rounds: Round) -> None:
    """Put a record comment holding `rounds` on the pull request."""
    record = RoundRecord(schema_version=SCHEMA_VERSION, rounds=list(rounds))
    comment = PullRequestComment(
        "IC_seed",
        host.operator.login,
        render_round_record(record),
        CREATED_AT,
        f"{host.pull_request.url}#issuecomment-seed",
        host.writes_as_app,
    )
    host.comments.append(comment)


def recorded_rounds(host: RecordingHost) -> list[Round]:
    """The rounds the host's record comment holds."""
    lookup = find_round_record(host.comments, host.participants)
    assert lookup.error is None
    return [] if lookup.record is None else lookup.record.rounds
