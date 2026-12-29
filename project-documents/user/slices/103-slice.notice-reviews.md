---
docType: slice-design
slice: notice-reviews
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies:
- 102
interfaces:
- 104
- 105
dateCreated: 20261130
dateUpdated: 20261130
status: complete
turns: 3
promptTokens: 105067
cachedTokens: 79340
cacheWriteTokens: 25721
completionTokens: 900
durationSeconds: 12.1
costUsd: 0.463782
usageRounds: 1
pricedRounds: 1
usageByModel:
  claude-fable-5-2:
    rounds: 1
    costUsd: 0.4637825
    completionTokens: 900
---

# Slice Design: notice-reviews

## Overview

This slice adds the watcher, the third command:

```
review-agent watch [--once] [--dry-run]
```

It polls each configured host for the operator's open pull requests, decides for each one whether a review has arrived that is newer than the one the round record names, and runs `run_round` on those, one at a time. With it, nobody has to start a round.

Strategic context: `user/architecture/100-arch.review-loop.md`, subsystem 8. This slice also decides how an unattended run recovers from a directory the worker made read-only (slice plan note on slice 103).

## Value

- **The concept's second step is done:** the tool notices reviews by itself. One person can leave it running for their own pull requests.
- **A hand-off ends the loop for a pull request** in the code, as the architecture's end rule says, and not only by a person choosing not to run `respond` again.
- **Slice 105 gets the process its container runs,** and slice 104 gets the place where the end rule is applied on each poll.

## Technical Scope

**Included:**

- The `watch` command, with `--once` and `--dry-run`.
- One new host read: the operator's open pull requests on a host.
- The watch decision: run a round, or not.
- The poll loop, its interval, and its handling of errors and signals.
- The configuration table `[watch]`.
- Removal of a tree that holds read-only directories.
- Two changes to slice 102's round: the watcher's refusals under the run lock (D2), and the head a crashed round is closed with (D5).

**Excluded:**

- The end rule, the merge and the measure (slice 104).
- The container, the second OS user, and starting the watcher at boot (slice 105).
- Webhooks. The watcher polls.
- Any state file. What the watcher remembers between polls is the line it last printed for each pull request, in memory (D7).
- Forks, as before.

## Dependencies

### Prerequisites

- Slice 102, complete.
- No new package.

### Interfaces Required

Checked on 20261130 with `gh` 2.102.0 on github.com.

- **The operator's open pull requests.** This query, checked with `updatedAt` also selected, returned the operator's open pull requests across repositories, with a further page:

  ```graphql
  query($pageSize: Int!, $cursor: String) {
    viewer {
      pullRequests(states: OPEN, first: $pageSize, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes { url }
      }
    }
  }
  ```

- **Removing a read-only tree.** On this machine (macOS, the project's interpreter) `shutil.rmtree` failed with `PermissionError` on a tree holding directories of mode 555, 333 and 000 and a symbolic link to a file outside it. After adding the owner's read, write and search permissions to every directory of the tree, top down and without following links, a second `shutil.rmtree` removed it, and the file outside was untouched.
- Not checked: the same query on the `ghe.com` host. It is checked when the tool is first run there.
- From slice 102: `run_round`, `read_round_context`, `HostPort.read_reviews`, `answered_review`, `check_round_can_start`, `last_round`, `close_crashed_round`, `render_respond_report`.

## Architecture

### Component Structure

Under `src/review_agent/`:

| Module | Responsibility |
|---|---|
| `cli.py` (changed) | The `watch` command: builds the host, the workspace and the worker as `respond` does, installs the `SIGTERM` handler, and calls `watch`. |
| `config/watch_config.py` | `WatchConfig`: `poll_seconds`. |
| `config/config.py` (changed) | `Config.watch`, optional. |
| `config/load.py` (changed) | `repository_key(ref)`, taken out of `lookup_repository`; `require_watch(config, path)`. |
| `host/port/host_port.py` (changed) | `list_open_pull_requests`. |
| `host/github_open_pull_requests.py` | The listing read: its pages and its mapping. `host/github.py` is at the file-size limit, so its method only calls this. |
| `host/github_queries.py`, `host/github_responses/` (changed) | `OPEN_PULL_REQUESTS_QUERY`; the response model. |
| `round/check_unattended_round.py` | `check_unattended_round`: the two refusals that hold for the watcher only (D2). |
| `round/run_round.py` (changed) | `unattended`: the same refusals under the run lock (D2). |
| `round/short_runs.py` (changed) | `close_crashed_round` records the head (D5). |
| `watch/watch_decision.py` | `WatchDecision`: whether to run, and one line for a person. |
| `watch/decide_watch.py` | `decide_watch`, a pure function (D2). |
| `watch/watcher.py` | `Watcher.poll()`: one pass over every host, with the reads for each pull request (Data Flow). |
| `watch/watch_loop.py` | `watch`: the startup check, the loop, the sleep; `install_sigterm_handler` (D5). |
| `watch/poll_result.py` | `PollResult`: whether anything failed, and the interval the poll's configuration gave. |
| `workspace/file_operations.py` (changed) | `remove_tree` restores the owner's permissions and removes again (D6). |

**The seam for tests.** `Watcher` takes the configuration path, the host, the workspace, the worker, the clock, `echo` (where its lines go) and `dry_run`. `watch` takes the watcher, `sleep` and `once`. Tests pass a scripted worker, a fixed clock, a list's `append` as `echo`, and a `sleep` that records its argument and stops the loop after a set number of calls. No test sleeps. Slice 102's `RecordingHost` holds one pull request and ignores `ref`, so the tests' support gains a host that holds one `RecordingHost` per pull-request URL, routes each call by `ref`, and answers the listing from the URLs it holds per host. The listing is added to `HostMethod`, so a failure of it can be scripted like any other.

### Data Flow

One poll, `Watcher.poll() -> PollResult`:

1. Load the configuration and call `require_watch`. A `ConfigError` is logged and the poll ends as failed, with no interval (D5).
2. For each distinct host among the configuration's keys, in sorted order: `list_open_pull_requests(host)`. An error is logged, that host is left out of this poll, and the poll is marked failed.
3. Keep the pull requests whose `repository_key` is a key of the configuration. The listing's order is kept.
4. For each one, in order:
   1. **Examine.** `read_round_context`, `read_reviews`, `answered_review`, `decide_watch`.
   2. Print the decision's line when it differs from the line last printed for this URL (D7).
   3. No round: go to the next one.
   4. Run: in a dry run, nothing more. Otherwise call `run_round(url, ..., dry_run=False, unattended=True)` and print its report with `render_respond_report`. A carried `failure` marks the poll failed.
   5. A `ReviewAgentError` from step 1 or 4 is logged, marks the poll failed, and the loop goes to the next pull request (D4).
5. Forget the line printed for every URL the listings of this poll did not return. A host whose listing failed keeps its lines.

`run_round` reads the pull request again under the run lock and makes its own checks, the watcher's two refusals among them (D2). The examination only decides whether to call it, so a change between the two is refused by `run_round`.

### State Management

- **On the host:** the round record, as before. The watcher adds nothing to it. Which review was last handled is read from it on every poll.
- **In the program:** the line last printed for each pull-request URL. It is used for output only, is empty at start and is never written to disk.
- **On disk:** nothing new.

## Technical Decisions

### D1 — The listing is one read per host
Status: decided
- `list_open_pull_requests(host)` returns the URLs of the operator's open pull requests on that host, from `viewer.pullRequests(states: OPEN)`, paged as the other lists are. The watcher keeps those in configured repositories.
- One read per host gives the same pull requests as a read per configured repository for less: a repository with thousands of open pull requests is never listed, and the author does not have to be filtered here. The architecture's subsystem 8 says so.
- The reference is parsed from the URL with `parse_pull_request_url`. Everything else is read by the examination, through the reads slice 102 already has.
- A node whose URL does not parse is a `HostError`.
- **A pull request that has closed is not listed.** A round left `started` on it by a killed run is therefore not closed by the watcher. A person's `respond` on it closes it, as slice 102 has it. Slice 104's measure must count such a round (Provides to Other Slices).
- Rejected: the search API (`is:pr is:open author:@me`). It has its own lower rate limit and an index that lags.

### D2 — The watch decision
Status: decided
- `decide_watch(context, review, now) -> WatchDecision`, where `review` is the answered review of slice 102. The first of these that holds decides:
  1. `check_round_can_start` returns a crashed round: run. `run_round` closes it.
  2. `check_round_can_start` raises: no round, with the refusal's message.
  3. `check_unattended_round` raises: no round, with the refusal's message.
  4. Otherwise: run, naming the review's id, author and time.
- `check_unattended_round(round_record, review)` raises a `RoundRefusedError` when the record's last round is `handed_to_person`, and when no review is due.
- **A review is due** when no round of the record names its id and its `submitted_at` is not earlier than the latest `review_submitted_at` in the record. With no review named in the record, any review by an allowed reviewer is due. This is the architecture's "newer than the review named": removing a reviewer from the configuration makes an older review the answered one, and that review is not due.
- **The same refusals hold under the run lock.** `run_round` takes a new keyword, `unattended`. The watcher passes `True` and `respond` passes `False`. With it, `run_round` calls `check_unattended_round` once it has read the review, after a crashed round has been dealt with, and the refusal is raised with nothing written. So a hand-off that a person's run recorded between the examination and the watcher's run stops the watcher's run.
- **A hand-off ends the loop for the pull request.** This covers a verdict that needs a person, a round that failed, and a crashed round that was closed. The watcher never retries any of them. This is the decision slice 102 left to this slice.
- **A failure `run_round` carries is such a hand-off, whatever caused it.** That includes a read of the branch's rules that failed once (slice 102, D8). It costs one round, and the pull request has no further automation until a person runs `respond`.
- **A person puts a pull request back in the loop by running `respond` by hand.** When that round ends as `finished`, the last round is no longer a hand-off and the watcher answers the next review. Nothing else is needed, and the round limit still holds.
- **The trigger is a review, not a finding.** A run by hand starts a round whenever there are unanswered findings. The watcher starts one only for a review that is due. So a finding left unanswered by a failed round is not picked up again by the watcher.
- **Any submitted review by an allowed reviewer is a trigger,** an approval or a review with no thread included. It is recorded as a `finished` round with nothing to do, and that round counts toward `round_limit`, as the architecture and slice 102 have it. At the limit the line of row 2 names the limit.
- **A run that returns without raising, and whose record writes succeeded, leaves the record so that the next decision is no round:** `run_round` closes the crashed round, or writes a round that names the review (finished with nothing to do, finished, or handed to a person). When a hand-off could not be written, the record is as it was: a round that had started stays `started` and is closed as crashed once it is old enough, and a round that had not started is decided again. A run whose `run_round` raised wrote nothing and is decided again on the next poll, as the architecture says of a host or runner error.
- `check_round_can_start` is called, not copied, and `RoundRefusedError` does not change.

### D3 — Every listed pull request is examined on every poll
Status: decided
- The watcher keeps nothing that lets it pass over a pull request. An edit to the configuration, a repaired record, and a change slice 104's end rule waits for are all seen on the next poll.
- **The cost** is four host calls for each open pull request of the operator's in a configured repository, on every poll. At the example interval of 120 seconds that is 120 calls an hour for each such pull request, against GitHub's limit of 5,000 an hour for a user. The operator sets `poll_seconds` for the number of pull requests they keep open. Past the limit the reads fail as `HostError` and are handled by D4.
- Rejected: remembering a pull request found with nothing to do and passing over it until the listing's `updatedAt` changes. It hid edits to the configuration and the record, it would have hidden a finished check from slice 104's end rule, and `updatedAt` has one-second resolution.

### D4 — One pull request's failure does not stop the watcher
Status: decided
- `Watcher.poll` catches `ReviewAgentError` around each pull request's examination and round, and around each host's listing. It logs the error with `logger.exception`, marks the poll failed, and goes on. This is a deliberate exception to the project's exception-handling rule: the handler catches the base error and does not re-raise it, because the loop is the service's boundary. A comment at each handler says so.
- An error that is not a `ReviewAgentError` is a bug and ends the process.
- An error that recurs on every poll (no commit identity, a host that is down) is logged on every poll. The interval is the only back-off.
- A failure `run_round` carried was already recorded as a hand-off and logged. The watcher prints the report and does not log it again.
- The run lock held by a run by hand, and a refusal under the lock (D2), are such errors for one poll: the pull request is examined again on the next.

### D5 — The loop, the interval and stopping
Status: decided
- **Configuration.** A new optional top-level table:

  ```toml
  [watch]
  poll_seconds = 120
  ```

  The value is this example's. `poll_seconds` is required in the table, 1 or more. The table is needed only by `watch`: without it `watch` fails with a `ConfigError` naming `watch.poll_seconds`, and `findings` and `respond` load the file as before.
- **Startup.** `watch` loads the configuration before the first poll. A `ConfigError`, a missing `[watch]` table or a configuration with no repository ends the command with exit code 1. After that the configuration is loaded again at each poll, so an edit takes effect without a restart, and a file that became invalid fails that poll only.
- **The loop.** Poll, sleep, repeat. The sleep starts when the poll ends, so a long round delays the next poll and never overlaps it.
- **The interval** is the `poll_seconds` of the last configuration that loaded with a `[watch]` table. The startup load gives the first value, and each poll's `PollResult` carries the value its configuration gave. A poll whose file is invalid, or has lost its `[watch]` table, is a failed poll; its line in the log names the interval that stays in use.
- **`--once`** makes one poll and exits: 0 when nothing failed, 1 when the poll was marked failed. It is the form for debugging and for the tests.
- **`--dry-run`** examines and prints each decision, and calls `run_round` for none. It writes nothing to the host and starts no model. It can be combined with `--once` or loop.
- **Stopping.** `SIGINT` and `SIGTERM` both end the process at once, with exit code 130. `install_sigterm_handler`, in `watch_loop.py`, sets a `SIGTERM` handler that raises `KeyboardInterrupt`; the `watch` command calls it before `watch`. Both signals then take the path slice 102 tested for Ctrl-C. Between polls nothing is lost. During a round it is a killed run. Slice 102 records a round as `started` only once the worker's work is done. A kill before that write leaves the record as it was, so the next poll decides again and runs the round again. A kill after it leaves the record `started`, and while the pull request stays open a later poll closes it as crashed once it is old enough. Rejected: finishing the current round first. A round lasts minutes, longer than a service manager waits.
- **A crashed round is closed with the head it left.** A run killed between its push and the record's second write leaves a pushed commit the record does not name. `close_crashed_round` therefore sets `head_after` to the pull request's head, as this run read it, when the round has none and the head differs from `head_before`. That head is the branch's at closing, so it also names a commit a person pushed after the kill. The round's reason already tells the person to look.
- **Two watchers on one state directory** are not prevented. The run lock is not waited for: the second's round fails on the lock, or, once the lock is free, is refused under it (D2).

### D6 — Removing what the worker made read-only
Status: decided
- When `shutil.rmtree` fails, `remove_tree` adds the owner's read, write and search permissions to every directory of the tree, top down and without following symbolic links, and calls `shutil.rmtree` once more. A second failure is raised and becomes the `WorkspaceError` it is today.
- This is the only change. Every removal in the workspace already goes through `remove_tree`: the worktree, a changed clone, the clone a marker condemns, the temporary clone, the worker's `gh` configuration directory.
- **When removal still fails** (a cause other than permissions), nothing new happens: the run's error names the path, a round that had started is recorded as a hand-off, and D2 stops the watcher from returning to that pull request. A worktree that cannot be removed affects its own pull request only. A clone that cannot be removed affects every pull request of its repository, and each is handed off the same way until a person removes it. That is accepted: it is a fault of the machine, and each hand-off names the path.
- Rejected: an `onexc` handler that restores permissions and calls the failed function again. `shutil.rmtree` reports a directory it cannot open with `os.open`, which cannot be called again with the path alone.
- Rejected: renaming what cannot be removed to a side directory. It hides a fault that will fill the disk.
- With slice 105's second OS user, files in the worktree belong to another user, and the operator's user cannot change their permissions. Slice 105's design must decide how the worktree stays removable; the slice plan's notes say so.

### D7 — What the watcher prints
Status: decided
- Everything the watcher says goes to stdout through `echo`; errors go to the log on stderr, as for the other commands, with the formatter they use.
- At start, one line per host: the host and the configured repositories on it.
- One line per pull request: the UTC time, the URL, whether a round runs, and the decision's explanation. For example, where `{time}`, `{url}`, `{id}` and `{login}` stand for values read at run time:

  ```
  {time}  {url}  run: review {id} by {login}
  {time}  {url}  no round: round 1 was handed to a person
  ```

  In a dry run `run:` reads `would run:`.
- A pull request's line is printed when it differs, the time aside, from the line last printed for that URL. So a poll in which nothing changed prints nothing, and after a start every pull request is printed once.
- After a round, the report `respond` prints, unchanged.
- `watch` sets the log to `INFO`, as `respond` does.
- The words before the colon are defined once. No code branches on the printed text.
- Everything from the host is escaped, as in slice 101.

## Implementation Details

### API Contracts

```python
class HostPort(Protocol):   # added
    def list_open_pull_requests(self, host: str) -> list[str]: ...   # URLs

@dataclass(frozen=True)
class WatchDecision:
    run: bool
    explanation: str

def check_unattended_round(
    round_record: RoundRecordLookup, review: SubmittedReview | None
) -> SubmittedReview: ...   # the due review; raises RoundRefusedError

def decide_watch(
    context: RoundContext, review: SubmittedReview | None, now: datetime
) -> WatchDecision: ...   # raises nothing

def run_round(..., *, dry_run: bool, unattended: bool) -> RoundRun: ...   # changed

class Watcher:
    def __init__(
        self, config_path: Path, host: HostPort, workspace: Workspace,
        worker: Worker, now: Callable[[], datetime],
        echo: Callable[[str], None], *, dry_run: bool,
    ) -> None: ...
    def poll(self) -> PollResult: ...   # raises no ReviewAgentError

def watch(
    watcher: Watcher, config_path: Path,
    sleep: Callable[[float], None], *, once: bool,
) -> PollResult: ...   # raises ConfigError at startup; returns only with once

def install_sigterm_handler() -> None: ...

def repository_key(ref: PullRequestRef) -> str: ...   # lowercased host/owner/name
def require_watch(config: Config, path: Path) -> WatchConfig: ...   # ConfigError
```

`PollResult`: `failed` (bool), and `poll_seconds` (the value this poll's configuration gave; `None` when it did not load).

## Integration Points

### Provides to Other Slices

- **104:** `Watcher.poll`, the place where the end rule is applied on each poll. Every open pull request in a configured repository is examined on every poll (D3), so a pull request that waits for the host's checks is seen again without anything more. `decide_watch`'s "no round" for a pull request at its round limit is the state the end rule starts from. The measure must count a round left `started` on a closed pull request as one that reached a person (D1).
- **105:** `review-agent watch`, the process the container runs; it stops on `SIGTERM` with exit code 130, reads the configuration again at each poll, and keeps nothing on disk beyond slice 102's state directory. D6 names what slice 105 must decide for the second user.

### Consumes from Other Slices

- From slice 102, unchanged: `read_round_context`, `read_reviews`, `answered_review`, `check_round_can_start`, `last_round`, `render_respond_report`, the run lock, and what `run_round` raises and carries.
- Changed here: `run_round` (`unattended`), `close_crashed_round`, `remove_tree`, `Config`, `lookup_repository` (it calls `repository_key`), `HostPort`, and the tests' support (the seam for tests).

## Success Criteria

### Functional Requirements

- [ ] `watch --once` on a configuration whose repositories hold an open pull request of the operator's with a due review runs one round on it, prints the decision line and the round's report, and exits 0.
- [ ] A second `watch --once` runs no round on that pull request and prints `no round`.
- [ ] `watch` without `--once` notices a review submitted while it runs, within one interval after the poll in progress, and runs the round without any further command.
- [ ] A pull request whose last round was handed to a person gets no round from the watcher, whatever reviews arrive. After a `respond` by hand that ends `finished`, it gets rounds again.
- [ ] A pull request in a repository with no configuration section is never read beyond the listing.
- [ ] `watch --dry-run` makes no write to the host and starts no worker.
- [ ] One pull request's error does not keep the others in the same poll from being examined.
- [ ] A worktree or clone holding read-only directories is removed at the end of a run and at the start of the next.

### Technical Requirements

- [ ] `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` pass with zero errors.
- [ ] `decide_watch` is tested row by row.
- [ ] `Watcher.poll` is tested with the per-URL recording host, a scripted worker and a fixed clock: each line of Test Cases that names a poll.
- [ ] `watch` is tested with a recording `sleep`: the startup errors, `--once`, and the interval of each sleep.
- [ ] `list_open_pull_requests` is tested through the replaying runner with a fixture recorded from github.com: its arguments, two pages, a GraphQL `errors` array and a non-zero exit.
- [ ] `remove_tree` is tested on real directories of mode 555, 333 and 000, nested, and with a symbolic link inside.
- [ ] A test through Typer covers `watch --once` with exit 0, with exit 1, and with no `[watch]` table.
- [ ] A test asserts that after each run of D2 that returns without raising and whose record writes succeeded, `decide_watch` on the record as written gives no round.

### Integration Requirements

- [ ] `respond` and `findings` behave as before with a configuration that has no `[watch]` table, and with one that has it.
- [ ] A `respond` by hand while the watcher is in a round fails on the run lock, and the watcher's round is not disturbed.

### Verification Walkthrough

Run on 20261130; every step gave the results below (step 7 after its `setup` command was corrected).

Names: `{name}` is `{operator}/review-agent-scratch`, where `{operator}` is the output of `gh api user --jq .login` (stop if it is empty). Its workflow posts one review comment on `calc.py` line 2 when a pull request opens. In this run `{pr1}` to `{pr4}` were pull requests 8, 9, 10 and 11 (branches `average-5` to `average-8`). To open a pull request, use the commands under "To run it again" in slice 102's walkthrough, with an unused branch name, and wait until `gh api repos/{name}/pulls/{number}/comments` lists the workflow's comment.

Copy `~/.config/review-agent/config.toml` first and put it back afterwards. Steps 4 to 6 write to `{name}` and spend on the model. Step 7 spends on the model and writes nothing. Reports and watcher lines go to stdout; progress and log lines go to stderr. Times in the lines are UTC.

1. **Build and checks.**

   ```bash
   uv sync
   uv run ruff check && uv run ruff format --check && uv run pyright && uv run pytest
   ```

   Output: `All checks passed!`, `258 files already formatted`, `0 errors, 0 warnings, 0 informations`, `783 passed` (about 2 to 3 minutes; the run showed 779, before four test cases added since).

2. **Configuration.** Reduce the file to the `{name}` section, so the watcher acts on no other repository, and take `request_review_from` out of that section (on this account GitHub drops the request, and the round would end as a hand-off). Keep `round_limit = 3` and `checks = [["python3", "-c", "import calc"]]`. Then, with no `[watch]` table:

   ```bash
   uv run review-agent watch --once; echo "exit $?"
   ```

   Nothing on stdout, `exit 1`, and on stderr:

   ```
   error: configuration {home}/.config/review-agent/config.toml has no watch.poll_seconds; add a [watch] table
   ```

   Run `uv run review-agent findings <a pull request of {name}>`, then add:

   ```toml
   [watch]
   poll_seconds = 30
   ```

   and run `findings` again. Its output is the same.

3. **What the watcher would do.** Open `{pr1}`. Then:

   ```bash
   uv run review-agent watch --once --dry-run; echo "exit $?"
   ```

   Output, `exit 0`:

   ```
   watching github.com: github.com/{name}
   2026-12-01T01:22:52Z  https://github.com/{name}/pull/1  no round: no review is due; the round record names review PRR_kwDOV-kS5s8AAAABay7qrA
   …
   2026-12-01T01:22:58Z  https://github.com/{name}/pull/7  no round: round 2 was handed to a person
   2026-12-01T01:23:00Z  https://github.com/{name}/pull/8  would run: review PRR_kwDOV-kS5s8AAAABbP08UA by github-actions, submitted 2026-12-01T01:22:44Z
   ```

   There is one line for each open pull request of the operator's, about 2 seconds apart. Nothing on `{pr1}` changed. Close any older pull request that shows `would run:` before step 4 (in this run none did).

4. **A round nobody started.** In one terminal:

   ```bash
   uv run review-agent watch
   ```

   The first poll prints a `no round:` line for each older pull request, then the `run:` line for `{pr1}` and the report of a full round, as in slice 102's walkthrough step 3 (`Round         1 of 3`, `wrote the round record: finished`). On GitHub the thread is answered and resolved and there is one record comment with round 1 `finished`. The next poll prints one `no round:` line for `{pr1}` (`no review is due; …`), and later polls print nothing (75 seconds were watched). Leave it running and open `{pr2}` in another terminal. The watcher prints its `run:` line within one interval of the workflow's review plus the time the poll takes to reach `{pr2}`: the poll examines pull requests one after another, oldest first, and the interval is counted from the end of a poll. In this run it was 36 seconds, with five pull requests ahead of `{pr2}`. After its round, one `no round:` line, then silence. Stop the watcher with Ctrl-C: it exits 130 and prints nothing more.

   To run this step from a script, start the watcher in its own process group with `SIGINT` not ignored, and send `SIGINT` to the group. A shell may start background jobs with `SIGINT` ignored.

5. **A hand-off is not retried.** Set `checks = [["false"]]`, open `{pr3}`, and run `uv run review-agent watch --once; echo "exit $?"`. After the `run:` line the report holds `Checks        false: failed (exit 1), then failed (exit 1)` and ends:

   ```
   Did
     wrote the round record: handed to a person (checks failed twice: `false`)
   Round record  https://github.com/{name}/pull/10#issuecomment-7297621717
   ```

   `exit 1`. Unlike `respond`, `watch` prints no `error:` line for a failed round: the reason is in the report, and stderr has the log line `the round failed`. The head of `{pr3}` is unchanged, its thread has no reply, and the record has round 1 `handed_to_person`. Run the command again: every line is `no round:`, `{pr3}`'s is `no round: round 1 was handed to a person`, and `exit 0`. Set `checks` back.

6. **Back in the loop by hand.** `uv run review-agent respond {pr3}` printed `Round         2 of 3` and `wrote the round record: finished`, exit 0. Then `uv run review-agent watch --once --dry-run` printed `no round: no review is due; the round record names review …` for `{pr3}`, not the hand-off.

7. **A read-only directory.** Open `{pr4}`, so there is an open finding. Set the scratch section's `setup` to

   ```toml
   setup = ["sh", "-c", "mkdir -p __pycache__/ro/inner && touch __pycache__/ro/inner/file && chmod -R a-w __pycache__"]
   ```

   and run `uv run review-agent respond {pr4} --dry-run`, then `find ~/.local/state/review-agent/worktrees`. The report shows `Setup         …: passed`, the worker's verdict, and the `Would do` list, exit 0. Stderr ends with one warning, which is expected:

   ```
   review_agent.workspace.file_operations: cannot remove {home}/.local/state/review-agent/worktrees/github.com/{name}/11, restoring the owner's permissions: [Errno 13] Permission denied: …
   ```

   There is no `error:` line, `find` lists no directory for `{pr4}` (the empty parent directories remain), and nothing on `{pr4}` changed. The tree must be under a path the repository ignores (the scratch repository ignores `__pycache__/`): a `setup` that leaves an untracked file is refused with `changed files in the worktree`.

8. **Put the configuration back** from the copy.

Not in the walkthrough: a round killed by `SIGTERM`, and the later closing of the round it left. The tests cover a kill during the worker (nothing is written, so a later poll decides again), a kill after the `started` record (the record stays `started`), and, with the fixed clock, the poll that closes a `started` round as crashed once `crashed_round_age_seconds` has passed.

### Test Cases

- A pull request with no due review: examined on every poll; its line is printed on the first poll only.
- A started round older than the age: run; the round is closed as handed to a person; the next poll gives no round.
- A crashed round whose pull request's head differs from its `head_before`: closed with that head as `head_after`. With the same head: closed with no `head_after`.
- A started round younger than the age: no round, with the refusal's message, nothing written.
- The last round `handed_to_person` and a newer review by an allowed reviewer: no round.
- The last round `finished` after an earlier hand-off, and a newer review: run.
- The record at the round limit and a newer review: no round, with the limit in the line.
- No review by an allowed reviewer, and unanswered findings: no round.
- A due review, and every thread already answered: run; the record gains a `finished` round with no verdicts; the next poll gives no round.
- The reviewer of the review the record names is removed from the configuration, and an older review by a remaining reviewer becomes the answered one: no round.
- The answered review is one an earlier round names, and the last round names no review or an older one: no round.
- `run_round` with `unattended` on a record whose last round was handed to a person after the examination: `RoundRefusedError`, nothing written; the watcher logs it, the poll is failed, and the next poll gives no round.
- `run_round` without `unattended` on the same record: the round starts, as before.
- Two record comments by the operator: no round, with the record's error in the line.
- A pull request from a fork: no round.
- The operator's open pull request in a repository with no section: not examined.
- A repository key written in another letter case than the host returns: its pull requests are examined.
- Two due pull requests in one poll: two rounds, one after the other, in the listing's order.
- The first pull request's examination raises a `HostError`: it is logged, the second is examined, the poll is failed, and the first is examined again on the next poll.
- `run_round` raises because the run lock is held: logged, and examined again on the next poll.
- `run_round` carries a failure: the report is printed, the poll is failed, and the next poll gives no round.
- `run_round` carries a failure whose hand-off could not be written after the started record: the record stays `started`; later polls give no round until the round is old enough, and then it is closed as crashed.
- The listing of one of two hosts fails: the other host's pull requests are examined, and the poll is failed.
- A pull request closes: it is no longer listed and is not examined.
- The configuration becomes invalid while the watcher runs: that poll is failed and logged, the sleep uses the last interval, and the next poll with a valid file goes on.
- The `[watch]` table is removed while the watcher runs: the same.
- `poll_seconds` is changed while the watcher runs: the sleep after the next poll uses the new value.
- A repository section is removed while the watcher runs: its pull requests are no longer examined.
- A dry run with a due pull request: `would run:` is printed once, and `run_round` is never called on any poll.
- `watch` with no repository configured: `ConfigError`, exit 1, no host call.
- A listing node whose URL is not a pull-request URL: `HostError`.
- `SIGTERM` to the process, with the handler installed, while a round's worker runs: `KeyboardInterrupt` leaves `run_round`, nothing is written, the worktree is removed and the run lock is free. After the round's `started` record: the same, and the record stays `started`. Through Typer: exit code 130.
- A directory of mode 555 holding a directory of mode 555 holding a file: `remove_tree` removes all of it.
- A directory of mode 333 holding a directory of mode 000 holding a file: `remove_tree` removes all of it.
- A read-only directory holding a symbolic link to a file outside the tree: the link is removed, and the file outside keeps its content and its mode.
- A tree `remove_tree` cannot remove after restoring permissions: `WorkspaceError` naming the path.

## Implementation Notes

### Development Approach

Suggested order:

1. `remove_tree` (D6), with its tests. It stands alone.
2. `[watch]`, `repository_key` and `require_watch` (D5).
3. `list_open_pull_requests`, with a fixture recorded from github.com, and the tests' per-URL host (D1).
4. `check_unattended_round`, `run_round`'s `unattended`, and `close_crashed_round` (D2, D5).
5. `decide_watch` (D2).
6. `Watcher.poll` (D3, D4, D7).
7. `watch`, the `SIGTERM` handler and the command (D5).
8. The verification walkthrough.

Effort: 3/5.
