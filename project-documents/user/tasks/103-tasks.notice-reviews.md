---
docType: tasks
slice: notice-reviews
project: review-agent
lld: user/slices/103-slice.notice-reviews.md
dependencies:
- 102
projectState: 'Slice 102 complete and merged: `review-agent respond <url>` runs a
  real round (record, commit, push, replies, resolves, review request, hand-off).
  Slice 103 design written and revised. No `watch` command yet.'
dateCreated: 20261130
dateUpdated: 20261130
status: complete
turns: 39
promptTokens: 3047909
cachedTokens: 2895298
cacheWriteTokens: 152551
completionTokens: 38911
durationSeconds: 388.3
costUsd: 2.578253
usageRounds: 1
pricedRounds: 1
usageByModel:
  claude-opus-5-5:
    rounds: 1
    costUsd: 2.5782525
    completionTokens: 38911
---

# Tasks: notice-reviews

## Context Summary

- Working on slice 103, `notice-reviews`. The design is `user/slices/103-slice.notice-reviews.md` ("the design" below). D1 to D7, "Data Flow", "API Contracts", "Component Structure", "Test Cases" and "Success Criteria" refer to its sections. Read the named section before each task.
- This slice adds `review-agent watch [--once] [--dry-run]`: it lists the operator's open pull requests on each configured host, decides for each whether a review is due, and runs `run_round` on those, one at a time. It also adds the `[watch]` table, makes `remove_tree` remove trees the worker made read-only, adds `unattended` to `run_round`, and makes `close_crashed_round` record the head it closes with.
- Slice 102 is the base: `run_round`, `read_round_context`, `HostPort.read_reviews`, `answered_review`, `check_round_can_start`, `last_round`, `close_crashed_round`, `render_respond_report`, the run lock, and the tests' `RecordingHost`, `RunStage` and `ScriptedWorker`.
- Prerequisites: as for slice 102. No new package. Live calls (`gh` on github.com), model spend and writes to the scratch repository of slice 102's walkthrough (`{operator}/review-agent-scratch`, see `DEVLOG.md`) are pre-authorized. `{operator}` is the output of `gh api user --jq .login`; stop if it is empty. Nothing writes to any other repository.
- Work on the slice branch `103-slice.notice-reviews` (Task 1). Read the target with `cf config get git.integration_branch`; empty means `main`. Commit only at the `**Commit**:` markers, from the repository root.
- No tool guide in `ai-project-guide/tool-guides/` covers this slice's tools (Python, Pydantic, Typer, `gh`); the slice 102 code is the reference for how each is used.
- Rules that apply to every task:
  - `project-documents/ai-project-guide/project-guides/rules/python.md`. Source files near 300 lines, functions near 50. One class per file for models and services; related small functions may share a module, as `config/load.py` and `workspace/file_operations.py` do. Each package's `__init__.py` exports its names. Every public module, class and function has a docstring. `host/github.py` is at 291 lines: its new method only calls the new module (Task 6).
  - Every handler logs with `logger.exception` before raising a named error `from` the caught one. The exceptions are D4's handlers in `Watcher.poll`, which catch `ReviewAgentError`, log it and do not re-raise; each has a comment saying the loop is the service's boundary (D4).
  - Values used in comparisons or printed as fixed words are defined once and imported (the line labels `run`, `would run`, `no round`; method names; the config key names). No code branches on printed text (D7). No silent fallback values.
  - After each task run `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` ("the four checks"). All must pass before the task is checked off.
  - **Existing tests.** Mechanical updates (a changed signature, a new required keyword, a new protocol method, a moved name, a pinned set, count or text) are made in the task that makes the change, in every test and support file it breaks. A test changes what it asserts only where a named design decision reverses the behavior it pins; note each such test under the task, with the decision. Tests named below are examples, not the whole list.
  - No test sleeps or reaches the network. Tests of `gh` calls use `tests/support/replaying_runner.py`. A "generated page" is a listing response built in the test by `open_pull_requests_page` (Task 7), not recorded. Tests that need git use real `git` under `tmp_path`, as slice 102's do.
- Next slice: 104, the end rule, the merge and the measure. It applies the end rule inside `Watcher.poll`.

## Tasks

### Task 1: Slice branch
**Effort**: 1/5

- [x] **Create the slice branch** `103-slice.notice-reviews` from the target, or switch to it if it exists.
- [x] **Success criteria**:
  - [x] `git branch --show-current` prints `103-slice.notice-reviews`, and the four checks pass on it before any change.

### Task 2: remove_tree restores the owner's permissions
**Effort**: 2/5
**Objective**: D6. The only change to the workspace.

- [x] **`remove_tree`** in `workspace/file_operations.py`: when `shutil.rmtree` raises `OSError`, add the owner's read, write and search bits to every directory of the tree, top down, then call `shutil.rmtree` once more. A second failure is logged and raised as the `WorkspaceError` it is today, naming the path.
  - [x] 1. Restore a directory's bits before listing it (a mode 000 or 333 directory cannot be listed until then).
  - [x] 2. Never follow a symbolic link: test entries with `is_dir(follow_symlinks=False)` (or `lstat`), and never `chmod` a link. A link to a file outside the tree must keep that file's mode.
  - [x] 3. Errors while restoring are not swallowed (`os.walk`'s default `onerror` ignores them; do not use it that way). An `OSError` while restoring is treated as the second failure.
  - [x] 4. The restoring walk is its own function in the same file. The first `rmtree` failure is logged with `logger.warning` naming the path, and its handler has a comment saying the retry handles it.
- [x] Every removal in the workspace already calls `remove_tree` (`workspace.py`, `refresh_clone.py`, `end_run.py`); no caller changes. `tests/test_workspace_worktree.py` patches `end_run_module.remove_tree`; it keeps working unchanged.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 3: Tests for remove_tree
**Effort**: 2/5

- [x] **`tests/test_file_operations.py`** (new), on real directories under `tmp_path` (skip the module when `os.geteuid() == 0`, since root ignores modes). Each Test Cases line on `remove_tree`:
  - [x] A directory of mode 555 holding a directory of mode 555 holding a file: all removed.
  - [x] A directory of mode 333 holding a directory of mode 000 holding a file: all removed.
  - [x] A read-only directory holding a symbolic link to a file outside the tree (that file mode 444): the link is removed; the outside file keeps its content and mode 444.
  - [x] A tree that cannot be removed after restoring (its parent directory is mode 555): `WorkspaceError` naming the path. Restore the parent's mode in a `finally` so `tmp_path` can be cleaned.
  - [x] A plain tree, a missing path and a symbolic link at the path behave as before.
- [x] **`tests/test_workspace_read_only.py`** (new), with a local workspace and `locked_worktree` (`tests/support/workspace_setup.py`), same root skip. Each makes a read-only tree (`ro/inner/file`, every directory mode 555) where the case says (Success Criteria: removed at the end of a run and at the start of the next):
  - [x] In the worktree, from inside the block: the worktree is gone when the block exits.
  - [x] In a leftover worktree directory at the worktree's path: the next `open_worktree` removes it and opens the worktree.
  - [x] In the clone, with a leftover marker (a killed run): the next `open_worktree` removes the clone and makes it again (`workspace.py` `_start_marker`).
  - [x] In a leftover temporary clone, with no clone: the next `open_worktree` removes it before cloning (`refresh_clone.py` `_clone`).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: remove trees the worker made read-only`

### Task 4: The [watch] table, repository_key and require_watch
**Effort**: 2/5
**Objective**: D5's configuration and Component Structure's config changes.

- [x] **`config/watch_config.py`**: `WatchConfig` (Pydantic, `extra="forbid"`), `poll_seconds: int`, required, 1 or more.
- [x] **`Config.watch: WatchConfig | None = None`**. `findings` and `respond` never read it.
- [x] **`repository_key(ref) -> str`** in `config/load.py`: lowercased `host/owner/name`. `lookup_repository` looks up with it; its error message still names the key as the URL wrote it (no visible change).
- [x] **`require_watch(config, path) -> WatchConfig`** in `config/load.py`: returns `config.watch`, or raises `ConfigError` naming the file and `watch.poll_seconds` when the table is absent.
- [x] **Exports**: `config/__init__.py` exports `WatchConfig`, `repository_key` and `require_watch`.
- [x] **Test support**: `tests/support/config_text.py` gains a `watch_table(poll_seconds)` helper returning the `[watch]` text.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 5: Tests for the configuration
**Effort**: 1/5

- [x] **`tests/test_config.py`**, real TOML under `tmp_path`:
  - [x] A file with `[watch] poll_seconds = 120` loads, and `config.watch.poll_seconds == 120`; without the table `config.watch` is None and the rest loads as before.
  - [x] `poll_seconds = 0`, a missing `poll_seconds` and an unknown key in `[watch]` are each a `ConfigError` naming the key.
  - [x] `require_watch` with no table: `ConfigError` naming `watch.poll_seconds`.
  - [x] `repository_key` lowercases each part; `lookup_repository` still finds a section written in another letter case.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the watch configuration table`

### Task 6: list_open_pull_requests
**Effort**: 3/5
**Objective**: D1. One new host read.

- [x] **Query**: `OPEN_PULL_REQUESTS_QUERY` in `host/github_queries.py`, the design's text (Interfaces Required): `viewer.pullRequests(states: OPEN, first: $pageSize, after: $cursor)` with `pageInfo { hasNextPage endCursor }` and `nodes { url }`.
- [x] **Response models**, one class per file under `host/github_responses/`: a node holding `url`, the viewer holding `pullRequests: Connection[...]`, the data holding `viewer`; `OpenPullRequestsResponse = GraphQLResponse[...]` and every new name added to `__init__.py`'s `__all__`.
- [x] **One read call**: move the body of `GitHubHost._call` (`runner.run` with `GH_TIMEOUT_SECONDS` and `gh_env()`, then `read_response(..., READ_CALL)`) into a function in `host/gh_calls.py` that also takes the runner. `GitHubHost._call` calls it; behavior is unchanged.
- [x] **`host/github_open_pull_requests.py`**: one function taking the runner, the page size and the host. It builds each page's argv with `build_argv(host, query, fields, typed)`: `cursor` in `fields` only when there is one, `pageSize` in `typed`. It reads pages with `read_pages`, each page through the read call above, with a read name constant (`"open pull requests"`). `data` absent is a `HostError` naming the read, as `identify_operator` does. Each node's URL is checked with `parse_pull_request_url`; a `TargetError` is logged and raised as a `HostError` naming the URL (D1). Returns the URLs in the listing's order.
- [x] **`GitHubHost.list_open_pull_requests(host)`** only calls that function with its runner and page size.
- [x] **`HostPort.list_open_pull_requests(self, host: str) -> list[str]`** (API Contracts).
- [x] **Test support**, so `RecordingHost` still satisfies `HostPort` (`tests/test_round_test_support.py` types it as one): `HostMethod.LIST_OPEN_PULL_REQUESTS`; `RecordingHost.list_open_pull_requests(host)` records the call with `(host,)` and returns its pull request's URL when `host` is its pull request's host and its state is open, else `[]`. It is not a write method.
- [x] **`tests/support/gh.py`**: `open_pull_requests_argv(page_size, cursor=None, host="github.com")`.
- [x] **Existing tests**: `tests/test_github_queries.py` pins seven queries; it becomes eight.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 7: Tests for list_open_pull_requests
**Effort**: 2/5

- [x] **`open_pull_requests_page(urls, has_next, cursor)`** in `tests/support/pages.py`: a generated listing response, as `threads_page` is for threads.
- [x] **Fixture, recorded from github.com** (pre-authorized read): run the query with `gh api graphql --hostname=github.com -f query=... -F pageSize=N` and, for page 2, `-f cursor=...`. Choose N so the operator's open pull requests fill exactly two pages (N = ceil(count / 2), the count from a first call with `pageSize=100`). Save as `tests/fixtures/github/open-pull-requests-page-1.json` and `-page-2.json`. Before saving, replace each URL's owner and repository with `example-owner` and `example-repo-{n}` (numbers and URL form kept, cursors kept), as `viewer.json` hides the login, so no private repository name is committed.

  If the operator has fewer than two open pull requests, record the one page there is with `pageSize=100` as `open-pull-requests-page-1.json` and test it as a single page (its argv and URLs). The two-page test then uses two generated pages, the first with `has_next` true and a cursor, with a comment saying why.
- [x] **`tests/test_github_open_pull_requests.py`** (new), through `ReplayingCommandRunner`:
  - [x] The argv of both pages, exactly, and the URLs of both pages joined in order (Technical Requirements).
  - [x] A GraphQL `errors` array: `HostError` naming the read. A non-zero exit: `HostError` with `gh`'s stderr.
  - [x] A generated page holding a URL that is not a pull-request URL: `HostError` (Test Cases).
  - [x] An empty generated page gives `[]`.
- [x] **Load test** (`rules/python.md`, load-test tier: a new paged network read), `tests/load/test_open_pull_requests_load.py`: `MAX_PAGES` generated pages of `PAGE_SIZE` URLs each through `GitHubHost.list_open_pull_requests`, asserting the call count, the URL count and a time bound, in the shape of `tests/load/test_github_paging_load.py`. The repository has no CI workflow; the test runs with `uv run pytest`, which collects `tests/load/`.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: list the operator's open pull requests`

### Task 8: Test support: a host of several pull requests and a clock that moves
**Effort**: 3/5
**Objective**: The design's "seam for tests". Test infrastructure, before the code it tests.

- [x] **Shared call recording**: move `RecordingHost._call`'s logic (record the call, raise a scripted `Failure` on the nth call, before or after applying) into a function in `tests/support/recording_host.py` that takes the call and failure lists, so both hosts use it. `RecordingHost` behaves as before.
- [x] **`pull_request(head_sha, ref, head_ref=PULL_BRANCH)`** in `tests/support/workspace_setup.py` gains `head_ref`; existing callers keep the default.
- [x] **`tests/support/pull_request_hosts.py`**: `PullRequestHosts`, a `HostPort` holding one `RecordingHost` per pull request, keyed by `PullRequestRef`:
  - [x] 1. Every method that takes a `ref` (or `pull_request`, for `pushes_bring_review`) is routed to that pull request's `RecordingHost`; an unknown ref fails the test with `AssertionError`.
  - [x] 2. `identify_operator(host)` and `list_open_pull_requests(host)` take no ref: each records the call in the object's own `calls` with `(host,)` and applies its own scripted failures (`fail`, as `RecordingHost` has). `identify_operator` returns the one operator the hosts share.
  - [x] 3. `list_open_pull_requests(host)` returns the URLs of the held pull requests on that host whose state is open, in the order they were added.
  - [x] 4. A helper adds a pull request. Each pull request in a stage has its own number, even across repositories. The helper publishes `refs/pull/{number}/head` in the local origin at the origin's head (`git update-ref`, as `make_origin` does), creates the branch `branch-{number}` there, and builds a `RecordingHost` over `pull_request(head, ref, head_ref=f"branch-{number}")` with the shared operator, the local origin and its git environment, as `host_for` does. So each pull request fetches its own ref and pushes to its own branch.
- [x] **`tests/support/watch_stage.py`**: `WatchStage` (dataclass) holding the local workspace (`round_workspace`), the `PullRequestHosts`, the configuration path, a `ScriptedWorker`, the echoed lines (a list), and a `MovableClock` (a small class: `now()` returns its time; `advance(seconds)`). A builder writes the configuration with one section per given repository key (from `config_text.section`) plus `watch_table(120)`. Every repository's clone URL is the one local origin.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `test: add a host of several pull requests for watcher tests`

### Task 9: The watcher's refusals under the run lock, and the crashed round's head
**Effort**: 2/5
**Objective**: D2's `check_unattended_round` and `unattended`, D5's crashed-round head.

- [x] **`round/check_unattended_round.py`**: `check_unattended_round(round_record, review) -> None` (API Contracts), raising `RoundRefusedError` (D2):
  - [x] 1. When the record's last round (`last_round`) is `handed_to_person`: the message names the round's number and that it was handed to a person.
  - [x] 2. When no review is due: the message says so, naming the review the record names when there is one. A review is due when `is_unrecorded_review(review, round_record)` (`round/record_facts.py`: not None, and not the review the last round names) and its `submitted_at` is not earlier than the latest `review_submitted_at` of any round in the record. Only that comparison is new code. With no `review_submitted_at` in the record, an unrecorded review is due.
  - [x] 3. Its docstring says it is called after `check_round_can_start`, which refuses a record that cannot be read.
- [x] **`run_round`** takes a required keyword `unattended: bool`. When true, it calls `check_unattended_round(context.round_record, review)` right after `answered_review`, before the started round is built and before `read_findings`; the refusal is raised with nothing written. A crashed round is still closed before (the crashed path returns earlier). Its docstring's `Raises` names this refusal.
- [x] **Callers**: `cli.respond` passes `unattended=False`; `tests/support/run_stage.py` `RunStage.run` and `tests/test_run_round.py` `dry_run` take and pass it (default `False` in the support method). `tests/test_cli_respond.py`'s `replace_round` also records `unattended`, and its tests assert it is `False`.
- [x] **`close_crashed_round(writer, crashed, head)`**: sets `head_after` to `head` when the crashed round has no `head_after` and `head` differs from its `head_before`; otherwise the heads are unchanged. `run_round` passes `context.pull_request.head_sha`. Update its docstring. `tests/test_run_round.py`'s `CRASHED` already has a `head_after`, so its assertion holds.
- [x] **Exports**: `round/__init__.py` exports `check_unattended_round`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 10: Tests for the refusals and the crashed round's head
**Effort**: 2/5

- [x] **`tests/test_check_unattended_round.py`** (new), in memory: last round handed to a person refuses even with a newer review; last round finished after an earlier hand-off with a newer review passes; no review refuses; the review the last round names refuses; an older review than the latest `review_submitted_at` refuses (the removed-reviewer case of D2); a record with no review named passes any review; no record passes any review.
- [x] **`tests/test_run_round_unattended.py`** (new), with `RunStage`:
  - [x] `run_round` with `unattended=True` on a record whose last round is handed to a person, with a newer review: `RoundRefusedError`, no write (Test Cases). With `unattended=False` on the same record: the round starts, as before (Test Cases).
  - [x] `unattended=True` and an old started round: the crashed round is closed (the refusal does not hide it).
  - [x] A crashed round with no `head_after` whose pull request's head differs from its `head_before`: closed with that head as `head_after`. With the same head: closed with no `head_after` (Test Cases).

  SIGTERM inside a round is tested in Task 17, which has the handler.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: refuse unattended rounds without a due review`

### Task 11: The watch decision
**Effort**: 2/5
**Objective**: D2's `decide_watch`.

- [x] **`watch/watch_decision.py`**: `WatchDecision` (frozen dataclass): `run: bool`, `explanation: str`.
- [x] **`watch/decide_watch.py`**: `decide_watch(context, review, now) -> WatchDecision`, raising nothing. The first row that holds decides (D2):
  - [x] 1. `check_round_can_start(...)` with the context's fields returns a crashed round: run; the explanation names the round and that it will be closed as crashed.
  - [x] 2. `check_round_can_start` raises `RoundRefusedError`: no round, the explanation is the error's message.
  - [x] 3. `check_unattended_round` raises: no round, the error's message.
  - [x] 4. Otherwise run, the explanation naming the review's id, author (`a deleted account` when None, as `check_round_can_start` words it) and its `submitted_at` in UTC.
- [x] **`watch/__init__.py`** exports the package's names. **`tests/test_imports.py`** `MODULES` gains `review_agent.watch`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 12: Tests for the watch decision
**Effort**: 3/5

- [x] **`tests/test_decide_watch.py`** (new), row by row, on an in-memory `RoundContext` (`tests/support/config_text.repository_config`, `pull_request`, records built from `Round`). Each decision-level Test Cases line:
  - [x] No due review: no round. A started round older than the age: run. A started round younger: no round with the refusal's message.
  - [x] Last round handed to a person and a newer review: no round. Last round finished after an earlier hand-off and a newer review: run.
  - [x] At the round limit with a newer review: no round, the limit in the explanation.
  - [x] No review by an allowed reviewer (review None), with unanswered findings: no round.
  - [x] The reviewer of the named review removed, an older review answered: no round.
  - [x] Two record comments by the operator: no round, the record's error in the explanation. A pull request from a fork: no round.
  - [x] A due review: run, naming the review's id and author.
- [x] **After each run, no round** (Technical Requirements), in `tests/test_decide_watch_after_run.py` (new) with `RunStage` and `unattended=True`: for each run of D2 that returns without raising and whose writes succeed (a crashed round closed; a due review with nothing to answer; a full round finished; a round handed to a person by a `needs_person` verdict; a round handed to a person by a worker failure), read the context again with `read_round_context` and the reviews, and assert `decide_watch` gives no round.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: decide whether the watcher runs a round`

### Task 13: Watcher.poll
**Effort**: 4/5
**Objective**: Data Flow, D3, D4 and D7.

- [x] **`watch/poll_result.py`**: `PollResult` (frozen dataclass): `failed: bool`, `poll_seconds: int | None`.
- [x] **Line labels**, defined once in `watch/` (e.g. `watch/line_labels.py`): `run`, `would run`, `no round`.
- [x] **`watch/watcher.py`**: `Watcher` with the API Contracts constructor. `poll()` follows Data Flow:
  - [x] 1. `load_config` and `require_watch`. A `ConfigError`: log it, return `PollResult(failed=True, poll_seconds=None)`.
  - [x] 2. Hosts: the first part of each configuration key, distinct, sorted. `list_open_pull_requests(host)` for each. A `ReviewAgentError`: log, mark failed, leave the host out.
  - [x] 3. Keep URLs whose `repository_key(parse_pull_request_url(url))` is a configuration key, in the listing's order. Nothing else is read for the others.
  - [x] 4. For each: `read_round_context(url, config_path, host)`, `host.read_reviews(context.ref)`, `answered_review(reviews, context.repository.reviewers)`, `decide_watch(context, review, now())`. Build the line body: URL, two spaces, the label (`run` / `would run` in a dry run / `no round`), `: `, the explanation, escaped with `escape_control_characters`. Echo `{UTC time}  {body}` only when the body differs from the one last echoed for this URL (D7), then remember it.
  - [x] 5. A decision to run, not a dry run: `run_round(url, ..., dry_run=False, unattended=True)`, then echo `render_respond_report(run)` with its final newline removed, since `echo` adds one; the output then equals what `respond` prints. A carried `failure` marks the poll failed and is not logged again (D4).
  - [x] 6. A `ReviewAgentError` from step 4 or 5: log, mark failed, go on to the next pull request.
  - [x] 7. Forget the remembered line of every URL the poll's listings did not return; keep those of a host whose listing failed.
  - [x] 8. Return `PollResult(failed, watch_config.poll_seconds)`.
- [x] **`Watcher.announce(config)`**: echoes one line per host: the host and its configured repository keys. Called by `watch` at startup (Task 16). Decided here: the design puts the startup lines in D7 but `watch` has no `echo`; the watcher owns all output.
- [x] **Handlers**: each `except ReviewAgentError` logs with `logger.exception` and has D4's comment. Nothing catches other exceptions.
- [x] Keep `poll` under the function-size rule by splitting the per-host and per-pull-request steps into private methods; split the file if it nears 300 lines.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 14: Tests for Watcher.poll: examination, rounds and lines
**Effort**: 3/5
**Objective**: Data Flow steps 2 to 5 and 7, D3 and D7, when nothing fails.

- [x] **`tests/test_watcher.py`** (new), with `WatchStage`, a scripted worker and the movable clock. Each Test Cases line on the poll's normal path:
  - [x] No due review: examined on every poll (`identify_operator`, then the pull request, comments and reviews reads on its host); its line printed on the first poll only.
  - [x] A started round older than the age: run, closed as handed to a person; the next poll gives no round.
  - [x] A due review with every thread answered: run; the record gains a `finished` round with no verdicts; the echoed report equals `render_respond_report` of that run without its final newline; the next poll gives no round.
  - [x] Two due pull requests in one poll: two rounds in the listing's order; each round's writes are on its own pull request's host only.
  - [x] A pull request in a repository with no section: no call for it beyond the listing. A repository key written in another letter case than the URL: examined.
  - [x] A fork: no round.
  - [x] A pull request whose author login holds a control character (refused as not the operator's): its line shows the login as `escape_control_characters` renders it (D7).
  - [x] A dry run with a due pull request: `would run:` printed once over two polls, `run_round` never called (no write, no worker call).
  - [x] A pull request closes: no longer listed or examined; its remembered line is forgotten, so if it reopens its line is printed again.
  - [x] `poll_seconds` changed: the next `PollResult` carries the new value. A repository section removed: its pull requests are no longer examined.
  - [x] `announce` prints one line per host naming its repositories.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the watcher's poll`

### Task 15: Tests for Watcher.poll: failures
**Effort**: 3/5
**Objective**: Data Flow steps 1, 6 and 7 and D4, when something fails.

- [x] **`tests/test_watcher_failures.py`** (new), same setup as Task 14. Each Test Cases line on the poll's failures:
  - [x] The first pull request's `read_pull_request` raises `HostError`: logged, the second examined, the poll failed, the first examined again on the next poll.
  - [x] The run lock held (as `test_held_lock_raises_before_any_host_call` holds it): logged, poll failed, examined again on the next poll.
  - [x] A hand-off recorded between the examination and the round (a `RecordingHost` subclass whose second `read_comments` first replaces the comments with a record whose last round is handed to a person, which then stays): `RoundRefusedError` logged, nothing written, poll failed; the next poll gives no round.
  - [x] `run_round` carries a failure (worker raises `WorkerError`): the report printed, the poll failed, the error not logged twice; the next poll gives no round.
  - [x] A carried failure whose hand-off write fails after the started record (`UPDATE_COMMENT` scripted to fail on the hand-off): the record stays `started`; later polls give no round until the clock passes the age; then it is closed as crashed.
  - [x] The listing of one of two hosts fails: the other host's pull requests are examined; the poll is failed; the failed host's remembered lines are kept.
  - [x] The configuration made invalid, and the `[watch]` table removed: `PollResult(failed=True, poll_seconds=None)`, logged, no host call.
  - [x] A `respond` by hand during the watcher's round: a worker step calls `run_round(..., unattended=False)` on the same workspace, catches the `WorkspaceError` and asserts it names the run lock, then makes its scripted edit and returns its scripted answer. The watcher's round ends `finished` with the scripted verdicts, and the poll is not failed (Integration Requirements).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `test: cover the watcher's failure paths`

### Task 16: The loop and the SIGTERM handler
**Effort**: 2/5
**Objective**: D5's startup, loop, interval and stopping.

- [x] **`watch/watch_loop.py`**: `watch(watcher, config_path, sleep, *, once) -> PollResult` (API Contracts):
  - [x] 1. Startup: `load_config`, `require_watch`, and a configuration with no repository raises `ConfigError` naming `repositories`. Each raises before any host call. Then `watcher.announce(config)`; the interval is the startup `poll_seconds`.
  - [x] 2. Loop: `result = watcher.poll()`; with `once`, return it. A `poll_seconds` in the result becomes the interval; when it is None, log an error naming the interval that stays in use. Then `sleep(interval)`. The sleep starts after the poll ends.
- [x] **`install_sigterm_handler()`** in the same file: sets a `SIGTERM` handler that raises `KeyboardInterrupt` (D5).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 17: Tests for the loop and the handler
**Effort**: 2/5

- [x] **`tests/test_watch_loop.py`** (new), with a real `Watcher` over `WatchStage` and a recording `sleep` that records its argument and raises a test-only exception after a set number of calls (the way out of the loop). The sleep may edit the configuration file before returning, to change it between polls.
  - [x] Startup errors: an invalid file, no `[watch]` table and no repository each raise `ConfigError` with no host call (Test Cases).
  - [x] `once`: one poll, its `PollResult` returned, `sleep` never called.
  - [x] The interval of each sleep: the startup value; after `poll_seconds` changes, the new value; after the file becomes invalid or loses `[watch]`, the last value, with a log line naming it; after a valid file returns, polling goes on (Test Cases).
- [x] **SIGTERM**, with a fixture that saves `signal.getsignal(SIGTERM)` and restores it after the test:
  - [x] With the handler installed and `RunStage` (`unattended=True`), a worker step sends `SIGTERM` to the process with `os.kill(os.getpid(), signal.SIGTERM)`: `KeyboardInterrupt` leaves `run_round`, the record stays `started`, the worktree directory is gone and the run lock is free (Test Cases).
    Decided: slice 102 writes the `started` record after the worker (`write_round`), so a `SIGTERM` while the worker runs writes nothing; that is tested, and "stays `started`" is tested with a `SIGTERM` at the thread reply. Design D5 and its Test Cases line corrected to match.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the watch loop and stop on SIGTERM`

### Task 18: The watch command
**Effort**: 2/5
**Objective**: Component Structure's `cli.py` change, D5 and D7.

- [x] **`watch` command** in `cli.py`, options `--once` and `--dry-run`, inside `report_errors()`. `cli.py` imports the loop function `watch`, so the command's Python function has another name and is registered with `@app.command(name="watch")`; the name is a constant.
  - [x] 1. `_show_progress()` (INFO, D7), `install_sigterm_handler()`.
  - [x] 2. Build the host, the workspace and the worker as `respond` does; `Watcher(config_path(), host, workspace, ProcessWorker(), partial(datetime.now, UTC), typer.echo, dry_run=dry_run)`.
  - [x] 3. `result = watch(watcher, config_path(), time.sleep, once=once)`. A failed result raises `typer.Exit(ERROR_EXIT_CODE)`. A startup `ConfigError` is printed by `report_errors` as an `error:` line, exit 1.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 19: Tests for the watch command
**Effort**: 3/5

- [x] **`tests/test_cli_watch.py`** (new), through Typer with a `ReplayingCommandRunner` and the `HOME` and `XDG_STATE_HOME` environment `tests/test_cli_respond.py` uses; a fixture restores the `SIGTERM` handler after each test. "A due pull request" below is a configuration with the `github.com/cli/cli` section and `[watch]`, and these replayed reads: a generated page listing `tests/support/dry_round_setup.py`'s `URL`, `viewer.json`, the open pull request `open_pull_request(head)` gives, a comments page with no comment, and a reviews page with one review by the configured reviewer.
  - [x] `--help` lists `watch`.
  - [x] `watch --once` with an empty generated page: exit 0 and the host line printed.
  - [x] `watch --once` on a due pull request, with `run_round` replaced through `monkeypatch` where `watch/watcher.py` imports it (returning a `RoundRun` from `tests/support/dry_rounds.py`): the `run:` line and the round's report printed, exit 0 (Functional Requirements: `watch --once` runs one round and exits 0).
  - [x] `watch --once --dry-run` on a due pull request, nothing replaced: the `would run:` line printed, exit 0, and no call beyond the replayed reads (any write or further read fails the replay).
  - [x] `watch --once` with the listing's `gh` exiting non-zero: exit 1, the error logged on stderr.
  - [x] No `[watch]` table: an `error:` line naming `watch.poll_seconds`, exit 1, no `gh` call (`failing_runner`).
  - [x] An empty `[repositories]` table with `[watch]`: an `error:` line naming `repositories`, exit 1, no `gh` call (Test Cases).
  - [x] `cli.watch` replaced through `monkeypatch` by a function that sends `SIGTERM` to the process: exit code 130, so the command installed the handler (Test Cases).
  - [x] `findings` on the recorded fixtures with a configuration that also has `[watch]` prints as before; `respond --dry-run` with that configuration behaves as without it (Integration Requirements).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the watch command`

### Task 20: Live walkthrough
**Effort**: 3/5
**Objective**: The design's Verification Walkthrough, steps 1 to 8, on the scratch repository. A step that fails because of this slice's code is a bug in this slice: fix it with a test, then run the step again. When a step fails, still run the steps that do not depend on it.

Decided: step 7's `setup` command now puts the read-only tree under the ignored `__pycache__/` (the drafted one left an untracked file, which a round refuses); step 4 ran `watch` as the child of a foreground driver script, because this run allows no background shell. The design's walkthrough was updated.

- [x] **Before**: copy `~/.config/review-agent/config.toml` to `config.toml.before-slice-103` beside it.
- [x] **Steps 1 and 2**: the four checks; the configuration reduced to the scratch section without `request_review_from`; the missing-table error; `[watch] poll_seconds = 30`; `findings` unchanged.
- [x] **Step 3**: open `{pr1}` with slice 102's walkthrough commands, then the dry run; close any older pull request that shows `would run:`.
- [x] **Step 4**: `watch` in one terminal (run it in the background with output to a file under a `mktemp -d` directory); the round on `{pr1}`, checked on GitHub; then `{pr2}` noticed within the interval; stop with `SIGINT`.
- [x] **Step 5**: `checks = [["false"]]`, `{pr3}`: hand-off, exit 1; then `no round:` naming the hand-off, exit 0. Set `checks` back.
- [x] **Step 6**: `respond {pr3}` ends `finished`; the dry run then names no due review, not the hand-off.
- [x] **Step 7**: the read-only `setup` on `{pr4}` with `respond --dry-run`: no `cannot remove` error, nothing left under `~/.local/state/review-agent/worktrees/`. Remove the `setup` line.
- [x] **Step 8**: put the configuration back from the copy, whatever the earlier steps gave.
- [x] **The design's walkthrough** is corrected to match what was run (it is marked a draft), and **`DEVLOG.md`** records `{pr1}` to `{pr4}`, each step's result, and every fact that differed from the design.
- [x] **Success criteria**:
  - [x] Steps 1 to 8 gave the expected results, and the four checks pass.

### Task 21: Final validation
**Effort**: 1/5
**Objective**: Confirm the checks earlier tasks made.

- [x] **Full checks**: the four checks pass with zero errors.
- [x] **Imports**: `tests/test_imports.py` imports `review_agent.watch` without Typer.
- [x] **Coverage**: each Test Cases line of the design has a test (Tasks 3 to 19), and each Technical Requirement's test exists.
- [x] **Success criteria**:
  - [x] The four checks pass and every item above is confirmed.

**Commit**: `docs: record slice 103 walkthrough and complete validation`
