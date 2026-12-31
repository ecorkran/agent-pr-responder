"""What a whole round needs in a test: a clock, a host, a workspace and a push."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path

from agent_pr_responder.errors import CommandTimedOutError
from agent_pr_responder.host.credentials import HostCredentials
from agent_pr_responder.host.port import (
    Operator,
    PullRequestComment,
    ReviewThread,
    ThreadComment,
)
from agent_pr_responder.process import CommandResult, CommandRunner, OsUser
from agent_pr_responder.round_record import Round, find_round_record
from agent_pr_responder.workspace import CommitIdentity
from tests.support.findings import CREATED_AT
from tests.support.git_repos import git
from tests.support.recording_host import HostMethod, RecordingHost
from tests.support.recording_runner import RecordingRunner
from tests.support.workspace_setup import (
    PULL_BRANCH,
    LocalWorkspace,
    local_workspace,
    pull_request,
)

NOW = datetime(2026, 11, 30, 12, 0, tzinfo=UTC)


def fixed_clock() -> datetime:
    """The time every round in a test sees."""
    return NOW


def round_workspace(
    tmp_path: Path,
    runner: CommandRunner | None = None,
    *,
    identity_set: bool = True,
    credentials: HostCredentials | None = None,
    commit_identity: CommitIdentity | None = None,
) -> LocalWorkspace:
    """A local workspace whose origin has the pull request's branch at the head."""
    local = local_workspace(
        tmp_path,
        runner,
        identity_set=identity_set,
        credentials=credentials,
        commit_identity=commit_identity,
    )
    git(local.origin, "branch", PULL_BRANCH, local.head, env=local.env)
    return local


def branch_head(local: LocalWorkspace) -> str:
    """The origin's head of the pull request's branch."""
    ref = f"refs/heads/{PULL_BRANCH}"
    return git(local.origin, "rev-parse", ref, env=local.env).strip()


def host_for(local: LocalWorkspace) -> RecordingHost:
    """A host holding the pull request of `local`, with its branch read there."""
    request = pull_request(local.head)
    assert request.author_login is not None
    return RecordingHost(
        Operator(request.ref.host, request.author_login),
        request,
        origin=local.origin,
        git_env=local.env,
    )


def open_thread(
    thread_id: str, author: str = "reviewer", body: str | None = None
) -> ReviewThread:
    """An unresolved thread with one comment, by default the allowed reviewer's."""
    comment = ThreadComment(
        author,
        f"comment on {thread_id}" if body is None else body,
        CREATED_AT,
        f"https://host/c/{thread_id}",
    )
    return ReviewThread(thread_id, False, False, "file.txt", 1, (comment,), False)


def rounds_written(host: RecordingHost) -> list[Round]:
    """The last round of each record body written, in order, failed or not."""
    record_writes = {HostMethod.CREATE_COMMENT, HostMethod.UPDATE_COMMENT}
    written: list[Round] = []
    for call in host.writes():
        if call.method not in record_writes:
            continue
        body = str(call.arguments[1])
        comment = PullRequestComment("IC", host.operator.login, body, CREATED_AT, "")
        record = find_round_record([comment], host.participants).record
        assert record is not None
        written.append(record.rounds[-1])
    return written


class PushThenTimeout(RecordingRunner):
    """Runs `git push` for real, then reports it as timed out."""

    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        stdin_text: str | None = None,
        run_as: OsUser | None = None,
    ) -> CommandResult:
        result = super().run(
            argv,
            timeout=timeout,
            env=env,
            cwd=cwd,
            stdin_text=stdin_text,
            run_as=run_as,
        )
        if "push" in argv:
            raise CommandTimedOutError(f"{' '.join(argv)} took too long")
        return result
