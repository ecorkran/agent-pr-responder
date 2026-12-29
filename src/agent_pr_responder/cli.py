"""The agent-pr-responder command line."""

from __future__ import annotations

import io
import logging
import os
import sys
import time
from collections.abc import Generator
from contextlib import contextmanager
from datetime import UTC, datetime
from functools import partial
from typing import Annotated

import typer

from agent_pr_responder.config import config_path
from agent_pr_responder.encoding import TEXT_ENCODING
from agent_pr_responder.end import end_pull_request
from agent_pr_responder.end_report import render_end_report
from agent_pr_responder.errors import AgentPrResponderError
from agent_pr_responder.findings_report import render_findings_report
from agent_pr_responder.host.github import PAGE_SIZE, GitHubHost
from agent_pr_responder.log_formatter import OneLineFormatter
from agent_pr_responder.measure import collect_measure
from agent_pr_responder.measure_report import render_measure_report
from agent_pr_responder.process import (
    CommandRunner,
    SubprocessCommandRunner,
    find_os_user,
    gh_config_directories,
)
from agent_pr_responder.respond_report import render_respond_report
from agent_pr_responder.review_state import read_review_state
from agent_pr_responder.round import run_round
from agent_pr_responder.target import PullRequestRef
from agent_pr_responder.terminal_escape import escape_control_characters
from agent_pr_responder.watch import Watcher, install_sigterm_handler, watch
from agent_pr_responder.worker import ProcessWorker
from agent_pr_responder.worker_user import resolve_worker_user
from agent_pr_responder.workspace import Workspace, state_dir

LOGGER_NAME = "agent_pr_responder"
STDOUT_FD = 1
ERROR_EXIT_CODE = 1
# `watch` names the loop function in this module, so the command's name is given.
WATCH_COMMAND = "watch"

app = typer.Typer(no_args_is_help=True)

_log_handler: logging.Handler | None = None


@app.callback()
def main(ctx: typer.Context) -> None:
    """Answer an AI reviewer's findings on a pull request."""
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding=TEXT_ENCODING)
    _set_up_logging()
    if ctx.obj is None:
        ctx.obj = SubprocessCommandRunner()


def _set_up_logging() -> None:
    """Replace the handler an earlier call added with one on the current stderr."""
    global _log_handler
    logger = logging.getLogger(LOGGER_NAME)
    if _log_handler is not None:
        logger.removeHandler(_log_handler)
    handler = logging.StreamHandler(sys.stderr)
    handler.setLevel(logging.ERROR)
    handler.setFormatter(OneLineFormatter())
    logger.addHandler(handler)
    _log_handler = handler


@contextmanager
def report_errors() -> Generator[None]:
    """The process boundary: report the package's errors or a closed pipe, exit 1."""
    try:
        yield
    except AgentPrResponderError as error:
        typer.echo(f"error: {escape_control_characters(str(error))}", err=True)
        raise typer.Exit(ERROR_EXIT_CODE) from error
    except BrokenPipeError as error:
        # The reader closed stdout: point fd 1 and sys.stdout at devnull, as the
        # Python documentation's note on SIGPIPE does, so the flush at exit
        # writes nothing.
        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, STDOUT_FD)
        sys.stdout = open(os.devnull, "w", encoding=TEXT_ENCODING)
        raise typer.Exit(ERROR_EXIT_CODE) from error


@app.command()
def findings(
    ctx: typer.Context,
    url: Annotated[str, typer.Argument(help="The pull request's URL.")],
) -> None:
    """Print the operator, the round record and every finding of a pull request."""
    with report_errors():
        runner: CommandRunner = ctx.obj
        host = GitHubHost(runner, PAGE_SIZE)
        state = read_review_state(url, config_path(), host)
        typer.echo(render_findings_report(state), nl=False)
        if state.context.round_record.error is not None:
            raise state.context.round_record.error


@app.command()
def respond(
    ctx: typer.Context,
    url: Annotated[str, typer.Argument(help="The pull request's URL.")],
    dry_run: Annotated[
        bool,
        typer.Option(
            "--dry-run",
            help="Judge and fix in a worktree and print what would be written.",
        ),
    ] = False,
) -> None:
    """Judge every finding, fix the real ones, and write the round."""
    with report_errors():
        _show_progress()
        runner: CommandRunner = ctx.obj
        # First: a half-set-up instance ends here, before any host call.
        workspace = _round_workspace(runner)
        host = GitHubHost(runner, PAGE_SIZE)
        run = run_round(
            url,
            config_path(),
            host,
            workspace,
            ProcessWorker(),
            partial(datetime.now, UTC),
            dry_run=dry_run,
            unattended=False,
        )
        typer.echo(render_respond_report(run), nl=False)
        # A real round records a failure and carries it; a dry run's is the one
        # the preparation carried.
        failure = run.failure
        if failure is None and dry_run and run.prepared is not None:
            failure = run.prepared.failure
        if failure is not None:
            raise failure


@app.command()
def end(
    ctx: typer.Context,
    url: Annotated[str, typer.Argument(help="The pull request's URL.")],
    dry_run: Annotated[
        bool,
        typer.Option(
            "--dry-run", help="Decide and print what would be done; write nothing."
        ),
    ] = False,
) -> None:
    """Apply the end rule: wait, pass the pull request, or hand it to a person."""
    with report_errors():
        runner: CommandRunner = ctx.obj
        path = config_path()
        run = end_pull_request(
            url,
            path,
            GitHubHost(runner, PAGE_SIZE),
            _workspace(runner),
            partial(datetime.now, UTC),
            dry_run=dry_run,
        )
        typer.echo(render_end_report(run, path), nl=False)


@app.command()
def report(ctx: typer.Context) -> None:
    """Count how many reviewed pull requests reached a person."""
    with report_errors():
        runner: CommandRunner = ctx.obj
        path = config_path()
        measure = collect_measure(path, GitHubHost(runner, PAGE_SIZE))
        typer.echo(render_measure_report(measure, path), nl=False)
        # As `findings` does: the report is printed, then the first record error.
        if measure.unreadable:
            raise measure.unreadable[0][1]


@app.command(name=WATCH_COMMAND)
def watch_command(
    ctx: typer.Context,
    once: Annotated[
        bool, typer.Option("--once", help="Make one poll and exit.")
    ] = False,
    dry_run: Annotated[
        bool,
        typer.Option("--dry-run", help="Print each decision and run no round."),
    ] = False,
) -> None:
    """Notice reviews on your open pull requests and run the rounds that are due."""
    with report_errors():
        _show_progress()
        install_sigterm_handler()
        runner: CommandRunner = ctx.obj
        path = config_path()
        workspace = _round_workspace(runner)
        watcher = Watcher(
            path,
            GitHubHost(runner, PAGE_SIZE),
            workspace,
            ProcessWorker(),
            partial(datetime.now, UTC),
            typer.echo,
            dry_run=dry_run,
        )
        # The loop returns only with `--once`; otherwise a signal ends it.
        if watch(watcher, path, time.sleep, once=once).failed:
            raise typer.Exit(ERROR_EXIT_CODE)


def clone_url(ref: PullRequestRef) -> str:
    """The HTTPS URL agent-pr-responder clones a pull request's repository from."""
    return f"https://{ref.host}/{ref.owner}/{ref.repository}.git"


def _workspace(runner: CommandRunner) -> Workspace:
    """The workspace of a command that runs nothing in a worktree: no worker user."""
    return Workspace(runner, state_dir(os.environ), clone_url, os.environ, None)


def _round_workspace(runner: CommandRunner) -> Workspace:
    """The workspace `respond` and `watch` run rounds in (design D3, D7).

    Resolves the worker user, then proves it cannot reach the sign-ins. Runs
    before the configuration is loaded and before any host call.

    Raises:
        IsolationError: the instance is half set up, or the user reaches a sign-in.
    """
    user = resolve_worker_user(os.environ, os.geteuid(), find_os_user)
    workspace = Workspace(runner, state_dir(os.environ), clone_url, os.environ, user)
    hidden = [workspace.home, config_path(), *gh_config_directories(os.environ)]
    workspace.check_isolation(hidden)
    return workspace


def _show_progress() -> None:
    """Let the round's INFO progress lines through to stderr (design D11)."""
    logging.getLogger(LOGGER_NAME).setLevel(logging.INFO)
    if _log_handler is not None:
        _log_handler.setLevel(logging.INFO)
