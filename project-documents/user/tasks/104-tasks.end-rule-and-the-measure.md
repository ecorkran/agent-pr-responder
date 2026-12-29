---
docType: tasks
slice: end-rule-and-the-measure
project: review-agent
lld: user/slices/104-slice.end-rule-and-the-measure.md
dependencies:
- 102
- 103
projectState: 'Slices 102 and 103 complete and merged: `respond` runs a real round
  and `watch` notices reviews and runs due rounds unattended. Slice 104 design written
  and revised (review: CONCERNS, rulings recorded 20261201). No `end` or `report`
  command, no outcome in the round record, no merge.'
dateCreated: 20261201
dateUpdated: 20261201
status: complete
turns: 51
promptTokens: 4078247
cachedTokens: 3860027
cacheWriteTokens: 218130
completionTokens: 50724
durationSeconds: 557.6
costUsd: 3.53248
usageRounds: 4
pricedRounds: 4
usageByModel:
  claude-opus-5-5:
    rounds: 4
    costUsd: 3.5324793999999997
    completionTokens: 50724
revision_number: 3
---

# Tasks: end-rule-and-the-measure

## Context Summary

- Working on slice 104, `end-rule-and-the-measure`. The design is `user/slices/104-slice.end-rule-and-the-measure.md` ("the design"). D1 to D9, "Data Flow", "API Contracts", "Component Structure", "Test Cases" and "Success Criteria" refer to its sections. Read the named section before each task.
- This slice adds `review-agent end <pr> [--dry-run]` (the end rule on one pull request: wait, pass, or hand off; a pass merges where `merge_method` is set and otherwise records `ready`), the end rule on every watcher poll, the round's `outcome`, and `review-agent report` (the share of reviewed pull requests that reached a person, read from the host).
- Slices 102 and 103 are the base: `read_round_context`, `check_round_can_start`, `check_unattended_round`, `hand_off_reason`, `RoundRecordWriter`, `find_round_record`, `Workspace.run_lock`, `Watcher`, `repository_key`, and the tests' `RecordingHost`, `PullRequestHosts` and `WatchStage`.
- Prerequisites: as for slice 103. No new package. Live `gh` reads on github.com, model spend, and writes and merges on the scratch repository (`{operator}/review-agent-scratch`, see `DEVLOG.md`) are pre-authorized. `{operator}` is the output of `gh api user --jq .login`; stop if it is empty. Nothing writes to any other repository.
- Work on the slice branch `104-slice.end-rule-and-the-measure` (Task 1). Read the target with `cf config get git.integration_branch`; empty means `main`. Commit only at the `**Commit**:` markers, from the repository root.
- No tool guide in `ai-project-guide/tool-guides/` covers this slice's tools (Python, Pydantic, Typer, `gh`); the existing code is the reference for how each is used.
- Rules that apply to every task:
  - `project-documents/ai-project-guide/project-guides/rules/python.md`. Source files near 300 lines, functions near 50. Modules hold what the design's Component Structure puts in them. Each package's `__init__.py` exports its names. Every public module, class and function has a docstring.
  - Every handler logs with `logger.exception` before raising a named error `from` the caught one. The only handlers that do not re-raise are the merge call's in `end_pull_request` (D3: the read after it decides), the watcher's existing D4 handlers, and `_attend`'s `RoundRefusedError` handler around `check_loop_ended` (Task 17: a refusal is the "no round" line, as `decide_watch` treats one); each has a comment saying why.
  - Values used in comparisons or printed as fixed words are defined once and imported (outcome results, line labels, reasons, the `merge_method` key, enum values). No code branches on printed text. No silent fallback values.
  - After each task run `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` ("the four checks"). All must pass before the task is checked off.
  - A fixture "recorded from github.com" is the host's response, never written or completed by hand. If the named source does not hold what the task needs (no such comment, no pull request in that state), stop and report what is missing.
  - **Existing tests.** Mechanical updates (a changed signature, a new protocol method, a moved or renamed name, a pinned set, count or text) are made in the task that makes the change, in every test and support file it breaks. A test changes what it asserts only where a named design decision reverses the behavior it pins; note each such test under the task, with the decision. Tests named below are examples, not the whole list.
  - No test sleeps or reaches the network. Tests of `gh` calls use `tests/support/replaying_runner.py`. Tests that need git use real `git` under `tmp_path`.
- Next slice: 105, the container instance. It relies on a watcher that ends pull requests with no person.

## Tasks

### Task 1: Slice branch
**Effort**: 1/5

- [x] **Create the slice branch** `104-slice.end-rule-and-the-measure` from the target, or switch to it if it exists.
- [x] **Success criteria**:
  - [x] `git branch --show-current` prints `104-slice.end-rule-and-the-measure`, and the four checks pass on it before any change.

### Task 2: The outcome in the round record
**Effort**: 2/5
**Objective**: D4, and the Storage Schema.

- [x] **`round_record/outcome_result.py`**: `OutcomeResult` (`StrEnum`): `merging`, `merged`, `ready`, `handed_to_person`.
- [x] **`round_record/outcome.py`**: `Outcome` (Pydantic, `extra="ignore"` as `Round` has): `result: OutcomeResult`, `head: str`, `reason: str | None = None`, `decided_at: AwareDatetime`, converted to UTC as `Round._to_utc` does. A model validator requires a non-empty `reason` when `result` is `handed_to_person`.
- [x] **`Round.outcome: Outcome | None = None`**. Older records have no key and parse as before.
- [x] **Summary line** in `render.py`: after the line of a round that has an outcome, one line `- Round {n} outcome: {result}`, built from `result` alone, never from `reason`.
- [x] **`RoundRecordWriter.write_outcome(outcome)`**: writes the record with `outcome` set on its last round (`model_copy`), with `write`'s handling of a stale comment and a failed write. Move the shared create-or-update-and-mark-stale code of `write` into one private method that both call. Raises `RoundRecordError` when the record holds no round (callers check first).
- [x] **Exports**: `round_record/__init__.py` exports `Outcome` and `OutcomeResult`.
- [x] **Fixture, recorded from github.com** (pre-authorized read): `tests/fixtures/github/round-record-slice-102.md`, the body, verbatim, of a round-record comment that slice 102's or 103's walkthrough left on a scratch pull request. `{n}` is one of the pull request numbers `DEVLOG.md` gives for those walkthroughs. Read it with `gh api repos/{operator}/review-agent-scratch/issues/{n}/comments`, taking the comment whose first line is `ROUND_RECORD_MARKER`. If its JSON already holds an `outcome` key, stop: it is not a pre-slice record.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 3: Tests for the outcome
**Effort**: 2/5

- [x] **`tests/test_round_record.py`**:
  - [x] A record whose last round has each `OutcomeResult` renders and parses back equal; the summary holds `- Round {n} outcome: {result}` and not the reason text.
  - [x] `round-record-slice-102.md` parses (wrap it in a `PullRequestComment`); every round's `outcome` is None.
  - [x] An outcome `handed_to_person` with no reason is a `RoundRecordError`; a non-UTC `decided_at` is converted to UTC.
- [x] **`tests/test_round_record_writer.py`**:
  - [x] `write_outcome` on a record of two rounds sets the outcome on round 2 only, in one `update_comment`.
  - [x] A failed `write_outcome` marks the writer stale; the next write reads the comments again (as the existing `write` failure test does).
  - [x] `write_outcome` with no round raises `RoundRecordError` and makes no host call.
  - [x] A round written after an outcome (Test Cases): the new round has no outcome and the earlier round keeps its own.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the outcome to the round record`

### Task 4: merge_method
**Effort**: 2/5
**Objective**: D3's configuration, and D6's sentence on how to set it.

- [x] **`host/port/merge_method.py`**: `MergeMethod` (`StrEnum`): `merge`, `squash`, `rebase` (API Contracts). Exported from `host/port/__init__.py`.
- [x] **`RepositoryConfig.merge_method: MergeMethod | None = None`**. `MERGE_METHOD_KEY = "merge_method"` in `config/repository_config.py`, as `POLL_SECONDS_KEY` is defined in `watch_config.py`. Confirm no import cycle: `host/port` imports nothing from `config`.
- [x] **`config/merge_method_hint.py`**: `merge_method_hint(section: str, config_path: Path) -> str`, one sentence naming `MERGE_METHOD_KEY`, every `MergeMethod` value (iterated from the enum, never written out), the section as `[repositories."{section}"]`, and the path. `section` is the `Config.repositories` key (`repository_key(ref)` for a pull request). Exported from `config/__init__.py` with `MERGE_METHOD_KEY`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 5: Tests for merge_method
**Effort**: 1/5

- [x] **`tests/test_config.py`**: each of the three values loads into `MergeMethod`; no key gives None; `merge_method = "fast"` is a `ConfigError` whose message names `merge_method` and the three values (walkthrough step 2).
- [x] **`merge_method_hint`**: names the key, each `MergeMethod` value, the section and the path.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the merge_method configuration key`

### Task 6: The readiness read and the merge on GitHub
**Effort**: 3/5
**Objective**: API Contracts' readiness types, Interfaces Required, D2's read, D3's merge. `HostPort` does not change here (Task 7), so every task passes the four checks. The live fixtures are recorded in Task 8, so this task needs no live data.

Decided: the readiness query reads `headRefOid mergeStateStatus` and `commits(last: 1) { nodes { commit { oid statusCheckRollup { state } } } }`; `head_sha` is that commit's `oid` (the commit the check state belongs to). A pull request with no commit node is a `HostError`.

- [x] **`host/port/`**, one module each, all exported:
  - [x] `MergeState` (`StrEnum`): GitHub's eight values `BEHIND`, `BLOCKED`, `CLEAN`, `DIRTY`, `DRAFT`, `HAS_HOOKS`, `UNKNOWN`, `UNSTABLE` (Interfaces Required; `DRAFT` kept per D2).
  - [x] `ChecksState` (`StrEnum`): `EXPECTED`, `ERROR`, `FAILURE`, `PENDING`, `SUCCESS`.
  - [x] `MergeReadiness` (frozen dataclass): `head_sha`, `merge_state`, `checks: ChecksState | None`.
- [x] **Move** `_pull_request_of` from `host/github.py` to `host/gh_calls.py` as public `pull_request_of`; `github.py` calls it there. This keeps `github.py` near 300 lines and lets `github_merge.py` use it.
- [x] **`host/github_queries.py`**: `MERGE_READINESS_QUERY` (variables `owner`, `name`, `number`). `tests/test_github_queries.py` pins the query count at 8: make it 9.
- [x] **`host/github_responses/`**: the response models, one per file, following `ReviewsResponse`'s pattern; `mergeStateStatus` and the rollup `state` are `str` in the model (the rollup and `statusCheckRollup` itself nullable). Export them.
- [x] **`host/github_merge.py`**:
  - [x] `read_merge_readiness(runner, ref) -> MergeReadiness`, through `build_argv` and `read_call`, read name `merge readiness`. A `mergeStateStatus` or rollup state that `MergeState` or `ChecksState` does not hold is a `HostError` naming the value (API Contracts). A null rollup is `checks=None`.
  - [x] `merge(runner, ref, method, head_sha)`: runs `gh pr merge {number} --repo {host}/{owner}/{name} --{method} --match-head-commit {head_sha}` with `GH_TIMEOUT_SECONDS` and `gh_env()`; a non-zero exit raises `exit_error(result, name, WRITE_CALL)`; runner errors (timeout, start) are raised as they come. Logs `wrote {name}` at INFO. No `--delete-branch`, no `--auto`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 7: The readiness read and the merge on the host port
**Effort**: 2/5
**Objective**: API Contracts' host additions, except the listing (Task 19). The protocol and every implementation change together.

- [x] **`HostPort`** gains `read_merge_readiness(ref) -> MergeReadiness` and `merge(ref, method, head_sha) -> None`.
- [x] **`GitHubHost`**: `read_merge_readiness` and `merge`, each a docstring and one call into `github_merge`.
- [x] **`tests/support/recording_host.py`**: `HostMethod` gains `READ_MERGE_READINESS` and `MERGE`; `MERGE` joins `WRITE_METHODS`. `RecordingHost` gains `readiness: MergeReadiness | None = None` (a read with None raises `AssertionError`, as `_head_of` does) and `merge_applies: bool = True`. `merge` records `(method, head_sha)`; when `merge_applies`, its apply sets `pull_request` to state `MERGED` (`dataclasses.replace`). Scripted failures with `after=True` model a merge that applied and then raised.
- [x] **`tests/support/pull_request_hosts.py`**: both methods route to the pull request's host, as `read_reviews` does.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 8: Fixtures and tests for the readiness read and the merge
**Effort**: 3/5

- [x] **Fixtures, recorded from github.com** (pre-authorized reads and scratch writes): run `MERGE_READINESS_QUERY` with `gh api graphql` on scratch pull requests and save as `tests/fixtures/github/merge-readiness-{passing,failing,pending,no-checks}.json`: `CLEAN` with `SUCCESS`; `UNSTABLE` with `FAILURE`; a `PENDING` rollup; `CLEAN` with a null rollup (Interfaces Required lists where each was seen). For `pending`, push an empty commit to an open scratch pull request's branch and run the query at once; repeat if the workflow finished first. Record facts that differ from Interfaces Required in `DEVLOG.md`.
- [x] **`tests/test_github_merge.py`** (new), with the replaying runner (argv helpers in `tests/support/gh.py`):
  - [x] Each recorded fixture maps to its `MergeReadiness` (`head_sha` the fixture's commit oid).
  - [x] A response with merge state `DRAFT` (the passing fixture with that one value changed, built in the test) reads without error.
  - [x] An unknown merge state, and an unknown rollup state, raise `HostError` naming the value.
  - [x] A GraphQL `errors` array and a non-zero exit raise `HostError` naming the read (as `tests/test_github_host.py`'s errors-array test does).
  - [x] `merge`'s exact argv for each `MergeMethod`; a non-zero exit raises `HostWriteError` with `gh`'s stderr; a `CommandTimedOutError` from the runner is raised as it comes.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read merge readiness and merge on GitHub`

### Task 9: check_loop_ended
**Effort**: 2/5
**Objective**: D1 and D5's refusal.

Decided: the unreadable-record refusal of `check_round_can_start` is now the public `check_record_readable` (exported from `round`), used by both, so the wording is defined once.

- [x] **`check_pull_request`**: rename `_check_pull_request` in `round/check_round_can_start.py` to public `check_pull_request` and export it from `round/__init__.py`. No other change.
- [x] **`round/ended_message.py`**: `pull_request_ended(result: OutcomeResult) -> str` returning `the pull request ended: {result}` (D5). Exported from `round`. It lives in `round` because both `check_unattended_round` (Task 16) and `check_loop_ended` use it, and `end` imports `round`.
- [x] **`end/check_loop_ended.py`**: `check_loop_ended(repository, operator, pull_request, round_record) -> Round` raising `RoundRefusedError` for the first of D1's seven conditions, in that order, and otherwise returning the last round. Condition 1 uses `check_round_can_start`'s wording for an unreadable record; condition 4 uses `pull_request_ended`, and a last round whose outcome is `merging` is returned at condition 4, before conditions 5 to 7; condition 7's message is `round {n} waits for a review`. "Pushed nothing" is `head_after is None`. A record holding `round_limit` rounds or more is over (D1; `check_round_can_start` refuses at the same count).
- [x] **`end/__init__.py`** exports it. Add `review_agent.end` to `tests/test_imports.py`'s `MODULES`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 10: decide_end
**Effort**: 2/5
**Objective**: D2.

- [x] **`end/decide_end.py`**: `EndKind` (`WAIT`, `PASS`, `HAND_OFF`), `EndDecision` (frozen: `kind`, `reason: str`), and `decide_end(context, last_round, threads, readiness) -> EndDecision`, applying D2's table row by row; it raises nothing.
  - [x] Row 1: the judged head is `last_round.head_after`, or `head_before` when it is None. Hand off when `context.pull_request.head_sha` differs from it, or `readiness.head_sha` differs from `context.pull_request.head_sha`.
  - [x] Row 2: `answered_threads(rounds, threads)` (public, same module; the end report uses it) returns the threads whose ids have a verdict in any round; ids the pull request no longer has are skipped. The reason names how many are unresolved.
  - [x] Rows 4 to 7 name what holds: the pending checks, the uncomputed merge state, the missing check state, the failed checks, or the merge state's value.
  - [x] Each fixed reason text is a module constant; reasons with a value are built by one function each.
- [x] Exported from `end`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 11: Tests for check_loop_ended and decide_end
**Effort**: 2/5

- [x] **`tests/test_check_loop_ended.py`** (new), one test per D1 condition, and the Test Cases lines: an unreadable record; below the limit with a `head_after` (refused, `round {n} waits for a review`); the same with no `head_after` (returned); more rounds than a lowered `round_limit` (returned); exactly `round_limit` rounds with a `head_after` on the last (returned, not `waits for a review`); last round `started`, and `handed_to_person` (refused); outcome `ready` (refused with `the pull request ended: ready`); outcome `merging` (returned); outcome `merging` on a round with a `head_after`, below a raised `round_limit` (returned, not `waits for a review`); no record (refused); closed, merged, and fork pull requests (refused).
- [x] **`tests/test_decide_end.py`** (new), one test per D2 row, and the Test Cases lines: head differs from `head_after`, and from `head_before` when nothing was pushed; readiness head differs; a `fixed` thread of round 1 unresolved after round 2 (hand-off counting one); an unresolved thread no round answered, else clean (pass); a recorded thread id the pull request no longer has (not counted); a draft with passing checks; merge state `DRAFT` (the draft's hand-off); `PENDING` and `EXPECTED` (wait); `UNKNOWN` with `SUCCESS` (wait); null rollup with `CLEAN` (hand-off naming the missing check state); `FAILURE` with `UNSTABLE` (names the checks); `BLOCKED`, `BEHIND`, `DIRTY` with `SUCCESS` (names the state); `HAS_HOOKS` and `CLEAN` with `SUCCESS` (pass).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: decide whether a pull request's loop is over and whether it passes`

### Task 12: end_pull_request
**Effort**: 3/5
**Objective**: Data Flow's `end_pull_request`, D3, D4's order, and API Contracts' errors.

- [x] **`end/end_pull_request.py`**: `EndRun` (frozen: `context`, `last_round`, `threads: tuple[ReviewThread, ...] | None`, `readiness: MergeReadiness | None`, `decision: EndDecision`, `outcome: Outcome | None` (the outcome written, None when nothing was), `dry_run`), and `end_pull_request(url, config_path, host, workspace, now, *, dry_run) -> EndRun`. All of it under `workspace.run_lock()`:
  - [x] 1. `read_round_context`, then `check_loop_ended`; a refusal is raised with nothing more read.
  - [x] 2. Last outcome `merging`: the decision is a hand-off with the reason `a merge at {head} was not confirmed; the pull request is not merged` (the outcome's `head`). Written unless `dry_run`; no thread, readiness or merge call.
  - [x] 3. Read the threads and the readiness; `decide_end`. Wait, or any dry run: return with nothing written.
  - [x] 4. Hand off: write `handed_to_person` with the decision's reason.
  - [x] 5. Pass with no `merge_method`: write `ready`.
  - [x] 6. Pass with `merge_method`: write `merging`; call `host.merge(ref, method, head)`; catch `ReviewAgentError` from the call, log it with `logger.exception`, and keep it (comment: D3, the read decides). Then `read_pull_request` (its error raised; the record holds `merging`). `MERGED`: write `merged`. Otherwise write `handed_to_person` with `hand_off_reason(error, workspace.state_dir, workspace.home)` when the call raised, else `the merge was accepted and the pull request is not merged`.
  - [x] Every outcome's `head` is the judged head (`context.pull_request.head_sha`, equal to the round's head after row 1); `decided_at` is `now()`. Writes go through one `RoundRecordWriter` built from the context: move `run_round._record_writer` to `round/record_writer.py` as public `record_writer(host, context)`, exported from `round`, and call it from both `run_round` and here.
- [x] Fixed reasons are module constants. Exported from `end`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 13: Tests for end_pull_request
**Effort**: 3/5

- [x] **`tests/test_end_pull_request.py`** (new), with the recording host, `seed_record` and `recorded_rounds` (`tests/support/host_setup.py`), and a workspace from `round_workspace` (`tests/support/round_helpers.py`). Each Data Flow path, and the Test Cases lines:
  - [x] Pass, no `merge_method`: one write, outcome `ready` with the judged head.
  - [x] Pass with `merge_method` set: the two outcome writes hold `OutcomeResult.MERGING` and `OutcomeResult.MERGED`, in that order; `host.calls` holds one `HostMethod.MERGE` entry with the method and head.
  - [x] Wait: no write. Hand-off: `handed_to_person` with the reason.
  - [x] Null rollup with `merge_method` set: hand-off, no `merge` call.
  - [x] Merge exits non-zero (scripted `HostWriteError`), pull request open: hand-off with the error's first line; a second `end_pull_request` is refused by D5 (no second merge).
  - [x] Merge times out (`CommandTimedOutError`, `after=True`) and the pull request reads merged: `merged`. Times out before applying, pull request open: hand-off; a second run is refused.
  - [x] Merge returns and the pull request stays open (`merge_applies=False`): hand-off with the accepted-but-not-merged reason.
  - [x] Merged, and the write of `merged` fails: the error is raised and the record holds `merging`.
  - [x] Outcome `merging` on an open pull request: hand-off with the not-confirmed reason; no readiness read, no `merge`. In a dry run: no write.
  - [x] A readiness read fails: raised, nothing written; a second run with the read working applies the rule.
  - [x] No round record: refused; neither threads nor readiness read.
  - [x] A dry run on each decision (pass with and without `merge_method`, wait, hand-off): `host.writes()` is empty and no `merge` call.
  - [x] The lock held by another run: `WorkspaceError`, no host call.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: apply the end rule to one pull request`

### Task 14: The end report and the end command
**Effort**: 2/5
**Objective**: D7, and D6's ready sentence.

- [x] **`end_report.py`**: `render_end_report(run, config_path) -> str`: the pull request, the rounds, the answered threads and how many are resolved (`answered_threads`), the check state, the merge state, and the decision (wait with its reason; merged, ready or handed to a person with the reason). With `run.dry_run` the last line says what would be done. A ready decision's line ends with `merge_method_hint(repository_key(ref), config_path)`. When the threads or readiness were not read (the `merging` path) the report says so. Host text is escaped with `escape_control_characters`, as `respond_report.py` does.
- [x] **`cli.py`**: `end` command, argument `url`, option `--dry-run`, inside `report_errors()`: `end_pull_request` with `GitHubHost`, `_workspace(runner)` and `partial(datetime.now, UTC)`, then print the report. Exit 0 for any decision; a refusal or error exits 1 through `report_errors`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 15: Tests for the end report and command
**Effort**: 2/5

- [x] **`tests/test_end_report.py`** (new): each decision's last line, real and dry run; the ready line names the key, every `MergeMethod` value, the section and the path (Test Cases), and no hint when `merge_method` is set; a control character in a reason is escaped.
- [x] **`tests/test_cli_end.py`** (new), through Typer with a `ReplayingCommandRunner` and the environment `tests/test_cli_respond.py` uses: a pass recorded as `ready` (exit 0; the replayed `updateIssueComment` carries `"result":"ready"`); a refusal below the limit (exit 1, `error:` line); an unreadable record (exit 1). `--dry-run` replays no write.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the end command`

### Task 16: No unattended round after an outcome
**Effort**: 1/5
**Objective**: D6's first point.

- [x] **`check_unattended_round`**: before its other checks, refuse a record whose last round has an outcome, with `pull_request_ended(result)`. Its docstring says so.
- [x] **Tests** in `tests/test_check_unattended_round.py` and `tests/test_run_round_unattended.py`: a record whose last round has an outcome is refused, nothing written; `run_round` with `unattended=False` on the same record (below the limit) starts a round with no outcome; `run_round` with `unattended=False` on a record with an outcome that holds `round_limit` rounds is refused by the limit, nothing written, and the outcome stays (Test Cases). In `tests/test_decide_watch.py`: a record at its limit with an outcome gives the limit's line.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: start no unattended round after an outcome`

### Task 17: The end rule in the watcher
**Effort**: 3/5
**Objective**: D6, and Data Flow's "One poll of the watcher".

- [x] **`LineLabel`** gains `END = "end"`, `WOULD_END = "would end"`, `WAITING = "waiting"`.
- [x] **`watch/end_line.py`**: `end_line(run, config_path) -> tuple[LineLabel, str]`. Wait: `WAITING` with the reason. Otherwise `END` (or `WOULD_END` in a dry run) with `merged at {head}`, `ready at {head}` then the `merge_method_hint` sentence, or `handed to a person ({reason})`. A dry-run pass with `merge_method` reads `merge ({method}) at {head}`.
  Note: `ready_hint` in end_report.py is public (renamed from `_hint`) so `end_line` and the report share the one sentence.
- [x] **`Watcher`**: `_examine` returns the context with the decision. In `_attend`, for a "no round" decision call `check_loop_ended` on that context: a refusal prints the "no round" line as today; otherwise call `end_pull_request(url, …, dry_run=self._dry_run)` and print `end_line`'s line after it returns. Today's `_print_decision` call at the top of `_attend` moves into the branches, so each pull request gets one line per poll: the run line, the "no round" line only on a refusal, or the end line. Printing goes through one method that keeps today's print-when-changed rule and escaping for every label. A `ReviewAgentError` from `end_pull_request` is handled by `_attend`'s existing D4 handler. A "run" decision is handled as today, so the rule never applies in the poll that ran the round.
- [x] **Existing tests**: D1 reverses `tests/test_watcher.py`'s `test_a_due_review_with_nothing_to_answer_gets_one_finished_round`: its second poll now gives an end line (set `host.readiness`), not `no round: no review is due; the round record names review PRR_1` (Integration Requirements). Note it, and any other such test, under this task with D1. Any test whose host now reaches `read_merge_readiness` without a readiness set is updated mechanically.
  Note: D1 reversed `test_a_due_review_with_nothing_to_answer_gets_one_finished_round` in tests/test_watcher.py; its second poll now asserts `end: ready at {head}; {hint}` and a `ready` outcome (host.readiness set). It was the only watcher test that needed changing; no other test reached `read_merge_readiness` without a readiness set.
- [x] `watcher.py` stays near 300 lines.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 18: Tests for the watcher's end rule
**Effort**: 2/5

- [x] **`tests/test_watcher_end.py`** (new), with `WatchStage` and `PullRequestHosts`. The Test Cases lines:
  - [x] Pending, pending, success over three polls: `waiting:` printed once, then `end:`, and no `no round:` line; one outcome write.
  - [x] A round in this poll that pushed nothing: no end line and no outcome this poll; the next poll writes it.
  - [x] The first poll on a record written before this slice (seeded, finished, no `head_after`): the rule is applied and the outcome written.
  - [x] A dry run on a pull request that would pass with `merge_method` set: `would end:`; no write and no `merge` call.
  - [x] An `end: ready` line names the key, every value, the section and the path.
  - [x] A pull request with an outcome below its limit: `no round: the pull request ended: ready`, no write.
  - [x] A last round with outcome `merging` that pushed, below a raised `round_limit`, pull request open: `end: handed to a person (…)` with the not-confirmed reason; no `no round:` line, no round started, no `merge` call.
  - [x] A readiness read that fails: the poll is failed and logged; nothing written; the next poll applies the rule.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: apply the end rule on every watcher poll`

### Task 19: The listing of one author's pull requests
**Effort**: 3/5
**Objective**: D8's listing, and the third host addition. Its live fixtures are recorded in Task 20.

- [x] **`host/port/listed_pull_request.py`**: `ListedPullRequest` (frozen: `url`, `state: PullRequestState`). Exported.
- [x] **`HostPort.list_pull_requests(host, owner, name, author_login) -> list[ListedPullRequest]`**. Test hosts: `HostMethod.LIST_PULL_REQUESTS`; `RecordingHost` returns its pull request when the repository (compared lowercased) and author match; `PullRequestHosts` returns every held match and records the call on its own `calls`, as `list_open_pull_requests` does.
- [x] **`host/github_queries.py`**: `AUTHORED_PULL_REQUESTS_QUERY`: `search(type: ISSUE, query: $searchQuery, first: $pageSize, after: $cursor) { issueCount pageInfo { hasNextPage endCursor } nodes { ... on PullRequest { url state } } }`. `test_github_queries.py`'s count becomes 10. The open listing and its query are not changed.
- [x] **`host/github_responses/`**: the search connection (a `Connection` with `issueCount`) and its node and response models. Export them.
- [x] **Shared URL check**: move `_checked_url` from `github_open_pull_requests.py` to `gh_calls.py` as `checked_pull_request_url(url, read_name)`; both listings use it.
- [x] **`host/github_authored_pull_requests.py`**: `read_authored_pull_requests(runner, page_size, host, owner, name, author_login)`: `searchQuery` is `repo:{owner}/{name} is:pr author:{author_login}`; paged with `read_pages`; each URL checked; when the first page's `issueCount` is more than the nodes read, raise `HostError` naming both numbers (D8: a part is never counted as the whole).
- [x] **`GitHubHost.list_pull_requests`**: a docstring and one call.
- [x] `tests/support/pages.py` gains a generated search page builder, as `open_pull_requests_page` is.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 20: Fixtures and tests for the listing
**Effort**: 3/5

- [x] **Fixtures, recorded from github.com** (pre-authorized reads and scratch writes): `tests/fixtures/github/authored-pull-requests-page-{1,2}.json`, the pull requests of author `{operator}` in `{operator}/review-agent-scratch`. It must hold `OPEN`, `CLOSED` and `MERGED` among them; check with `gh search prs --repo {operator}/review-agent-scratch --author {operator}` and `--state open`, `--state closed`, `--merged` in turn. If none is merged, open a scratch pull request with a one-line change and merge it with `gh pr merge {n} --squash`, then record it in `DEVLOG.md`. Run the query once with `pageSize=100`, take `issueCount`, then record with `pageSize` = ceil(`issueCount` / 2). Check before saving: page 1 has `hasNextPage` true, page 2 has it false, and the two pages hold `issueCount` nodes in all. Replace the owner and repository in each URL with `example-owner` and `example-repo-1` (numbers kept, cursors kept), as the open listing's fixtures do.
- [x] **`tests/test_github_authored_pull_requests.py`** (new): the two recorded pages read in order with each state mapped; the exact argv of each page; a generated page whose `issueCount` is more than its nodes raises `HostError`; a GraphQL `errors` array; a non-zero exit; a URL that names no pull request raises `HostError`.
- [x] `tests/test_github_open_pull_requests.py` passes unchanged after the shared URL check moves.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: list one author's pull requests in a repository`

### Task 21: The measure
**Effort**: 3/5
**Objective**: D8 and D9; Data Flow's `collect_measure`.

- [x] **`measure.py`**:
  - [x] `Ending` (`StrEnum`): `handed_to_person`, `ready`, `merged`, `ended_outside`, `in_loop`.
  - [x] `classify_ending(record, state) -> Ending`: D8's five rules in order. A `started` last round on a pull request that is not open counts as handed.
  - [x] `latest_hand_off_reason(record, state) -> str`: the reason of the latest hand-off, from an outcome or a handed round; for a `started` round on a pull request that is not open, `CRASHED_ROUND_REASON`. A hand-off with no reason raises `RoundRecordError` (no placeholder).
  - [x] `Measure` (frozen): the count of each `Ending`, `reviewed`, `handed: tuple[(url, reason), ...]`, `unreadable: tuple[(url, RoundRecordError), ...]`, and `sections_without_merge: tuple[str, ...]` (configured keys with no `merge_method`, sorted). A `share` property: `(handed_to_person + ended_outside) / reviewed`, None when nothing is reviewed (D9: `ready` is not in the numerator).
    Note: `reviewed` is a property summing the five counts, not a stored field, so it cannot disagree with them.
  - [x] `collect_measure(config_path, host) -> Measure`: load the configuration; `identify_operator` once per distinct host; `list_pull_requests` for each configured key (`host/owner/name`); for each listed pull request `read_comments` and `find_round_record`. A lookup `error` goes to `unreadable`; no record or no round is left out; otherwise classify and count. Host errors are raised (D8).
- [x] Add `review_agent.measure` to `tests/test_imports.py`'s `MODULES`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 22: Tests for the measure
**Effort**: 2/5

- [x] **`tests/test_measure.py`** (new). `classify_ending`, one test per rule and the Test Cases lines: a handed round, then a finished round with outcome `merged` (handed); finished rounds with outcome `handed_to_person` (handed); round 1 outcome `handed_to_person`, round 2 outcome `ready` (handed); outcome `ready` (ready); `merging` on a merged pull request (merged) and on an open one (in loop); a `started` last round open (in loop) and closed (handed); no outcome, merged (ended outside).
- [x] `collect_measure` with `PullRequestHosts` and two configured repositories: counts, `reviewed`, the share, the handed list with reasons; a pull request with no record left out; an unreadable record in `unreadable` and in neither side of the share; a listing `HostError` raised; `sections_without_merge` with one section set, and empty with both set.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: collect the measure from the host`

### Task 23: The measure report and the report command
**Effort**: 2/5
**Objective**: D8's report.

- [x] **`measure_report.py`**: `render_measure_report(measure, config_path) -> str`: the five counts and `reviewed`; the share as a percentage, or a line saying no pull request was reviewed; one line per handed pull request (URL and reason); one line per unreadable record (URL and error); then, for each of `sections_without_merge`, `merge_method_hint(section, config_path)`. Host text escaped.
- [x] **`cli.py`**: `report` command inside `report_errors()`: `collect_measure(config_path(), GitHubHost(...))`, print the report, then raise the first unreadable record's error (exit 1), as `findings` raises its record error after printing.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 24: Tests for the measure report and the report command
**Effort**: 2/5

- [x] **`tests/test_measure_report.py`** (new): the counts and share; no reviewed pull request (zero counts, no share); handed lines; an unreadable line; the not-merging list (one of two set; none when both set); an escaped reason.
- [x] **`tests/test_cli_report.py`** (new), through Typer with a `ReplayingCommandRunner`: exit 0 with counts; no reviewed pull request, exit 0; an unreadable record, exit 1 with the report printed; a listing whose `issueCount` exceeds its nodes, an `error:` line and no counts, exit 1.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the report command`

### Task 25: Live walkthrough
**Effort**: 3/5
**Objective**: the design's Verification Walkthrough, steps 1 to 8, on the scratch repository, with slice 103's walkthrough conventions. A step that fails because of this slice's code is a bug in this slice: fix it with a test, then run the step again. When a step fails, still run the steps that do not depend on it.

- [x] **Before**: copy `~/.config/review-agent/config.toml` to `config.toml.before-slice-104` beside it. In the working file, delete every `[repositories."…"]` section except the scratch one (`[repositories."github.com/{operator}/review-agent-scratch"]`), so `watch` and `report` read and write only the scratch repository. Every key set below goes in that section.
- [x] **Steps 1 and 2**: the four checks; `merge_method = "fast"` in the scratch section, then `uv run review-agent findings {pr}` on any scratch pull request gives the `error:` line naming the key and the three values, exit 1; remove it; `round_limit = 3`.
- [x] **Before, the other pull requests**: the watcher applies the rule to every open pull request of the scratch repository, and `round_limit = 1` puts the ones earlier walkthroughs left open (`DEVLOG.md` lists them) past their rounds. Close each of them with `gh pr close`, so steps 4 to 6 act only on `{pr1}` to `{pr3}`. Step 7's report still counts them, as ended outside or handed; record those counts as they come.
- [x] **Step 3**:
  - [x] Open `{pr1}` on the scratch repository, with one finding for the reviewer, as slice 103's walkthrough opens one; wait for its review; `uv run review-agent respond {pr1}` runs round 1, which pushes.
  - [x] `uv run review-agent end {pr1} --dry-run`: `error:` saying round 1 waits for a review, exit 1.
  - [x] Set `round_limit = 1`. Wait until the push's workflow has finished (`gh pr checks {pr1} --watch`) before any further `end`: a head with no check state yet is handed to a person, and that outcome cannot be taken back.
  - [x] `end {pr1} --dry-run` (would be ready, exit 0, comment unchanged); `end {pr1}` (outcome `ready` in the record); `end {pr1}` again (`error:` … `the pull request ended: ready`, exit 1).
- [x] **Step 4**: `uv run review-agent watch --once --dry-run` prints the limit's `no round:` line for `{pr1}` and no `would end:` line.
- [x] **Step 5**:
  - [x] Open `{pr2}` as in step 3, wait for its review, and run `uv run review-agent respond {pr2}` (round 1 answers and resolves the thread).
  - [x] Unresolve the thread on GitHub ("Unresolve conversation"), and wait for the push's workflow to finish (`gh pr checks {pr2} --watch`).
  - [x] `uv run review-agent watch --once`: `{pr2}`'s line is `end: handed to a person (…)` naming one unresolved thread, exit 0, and the record's outcome is `handed_to_person` with that reason.
- [x] **Step 6**:
  - [x] Set `merge_method = "squash"` and `poll_seconds = 30` in the scratch section. `uv run review-agent watch --once --dry-run`: close any scratch pull request a `would end:` line names.
  - [x] Open `{pr3}` as in step 3. Run `uv run review-agent watch` in the background, output to a file under a `mktemp -d` directory. Once the review arrives, the first poll that sees it runs round 1 (`run:` line); a later poll may print `waiting:` while the workflow runs; then `end: merged at …`. Stop the watcher with `SIGINT`.
  - [x] `gh pr view {pr3} --json state --jq .state` prints `MERGED`.
- [x] **Step 7**: `uv run review-agent report` counts `{pr1}` ready, `{pr2}` handed, `{pr3}` merged, and lists the hand-offs with reasons.
- [x] **Step 8**: put the configuration back from the copy, whatever the earlier steps gave.
- [x] **The design's walkthrough** is corrected to match what was run (it is marked a draft), and **`DEVLOG.md`** records `{pr1}` to `{pr3}`, each step's result, and every fact that differed from the design.
- [x] **Success criteria**:
  - [x] Steps 1 to 8 gave the expected results, and the four checks pass.

Note: `poll_seconds` goes in a `[watch]` table, not the scratch section; `request_review_from` was removed from the scratch section for the run; step 6's watcher was driven by a script in its own process group because no background shell is allowed. See the design's walkthrough and `DEVLOG.md`.

If a step leaves the watcher running (a killed shell), stop it with `SIGINT` before step 8; an outcome a killed step left is ended by D4's `merging` rule or recorded as is, never edited by hand.

### Task 26: Final validation
**Effort**: 1/5
**Objective**: Confirm the checks earlier tasks made.

- [x] **Full checks**: the four checks pass with zero errors.
- [x] **Imports**: `tests/test_imports.py` imports `review_agent.end` and `review_agent.measure` without Typer.
- [x] **Coverage**: each Test Cases line of the design has a test (Tasks 3 to 24), and each Technical Requirement's test exists.
- [x] **`CHANGELOG.md`**: under `[Unreleased]`, one line each for `end`, `report`, `merge_method` and the watcher's end rule.
- [x] **Success criteria**:
  - [x] The four checks pass and every item above is confirmed.

**Commit**: `docs: record slice 104 walkthrough and complete validation`
