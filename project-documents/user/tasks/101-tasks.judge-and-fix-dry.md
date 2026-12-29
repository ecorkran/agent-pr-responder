---
docType: tasks
slice: judge-and-fix-dry
project: review-agent
lld: user/slices/101-slice.judge-and-fix-dry.md
dependencies: [100]
projectState: "Slice 101 complete: `review-agent respond <url> --dry-run` works; 427 tests pass; live walkthrough passed on the scratch pull request."
dateCreated: 20261124
dateUpdated: 20261127
status: complete
---

# Tasks: judge-and-fix-dry

## Context Summary

- Working on slice 101, `judge-and-fix-dry`. The design is `user/slices/101-slice.judge-and-fix-dry.md` ("the design" below). Section names such as D4 or "API Contracts" refer to it; read the named section before each task.
- This slice adds `review-agent respond <pull-request-url> --dry-run`: refusals (D2), a locked bare clone and a worktree (D3), an isolated environment (D4), a worker model in a child process (D5-D7), a clone snapshot check (D8), the own review and checks (D9), and a printed report. It writes nothing to the host.
- Slice 100 is the base: `read_review_state`, the configuration, the host port, `CommandRunner`, the findings functions and its tests. Several of its files and tests change here; D1, D2 and D10 list them.
- Prerequisites on the machine: `git` 2.32 or later, `gh` signed in to github.com, `claude` and `sq` on `PATH`, the Claude Code sign-in under `HOME`. `uv` provides `sq` through the new `squadron-ai` pin. Live calls and model spend are pre-authorized.
- Work on the slice branch `101-slice.judge-and-fix-dry` (Task 1). Read the target with `cf config get git.integration_branch`; an empty value means `main`. Commit only at the `**Commit**:` markers, from the repository root.
- Rules that apply to every task:
  - Python rules in `project-documents/ai-project-guide/project-guides/rules/python.md`; source files near 300 lines, functions near 50. One class per file; a package has one file per class, its functions in their own file, and an `__init__.py` exporting the names.
  - Every handler logs with `logger.exception` (logger from `logging.getLogger(__name__)`) before raising the named error `from` the caught one, except where the design says a handler carries or swallows (D11, D3's leftover removal, D10's `ProcessLookupError`); each such handler has a comment saying why.
  - Values used in comparisons are defined once and imported. No silent fallback values: a missing value is an error.
  - Every public module, class and function in `src` has a docstring. Each new package is added to `MODULES` in `tests/test_imports.py` in the task that creates it.
  - After each task, run `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` ("the four checks"). All must pass before the task is checked off.
  - Tests that need git use real `git` on repositories under `tmp_path`, never the network. Tests that need a runner without real processes use `tests/support/replaying_runner.py`.
- CI is waived until the repository has a remote (slice 106). The load test (Task 3) runs in the four checks.
- Next slice: 102, Respond for real. It extends `open_worktree`'s block and `prepare_round`'s result with the commit, the push and the host writes.

## Tasks

### Task 1: Branch, dependency and error types
**Effort**: 1/5
**Objective**: The slice branch, the Squadron pin and every new error (design Prerequisites, Component Structure).

- [x] **Create the slice branch** `101-slice.judge-and-fix-dry` from the target, or switch to it if it exists.
- [x] **Add `squadron-ai`** with `uv add`, pinned with `==` to the newest release on PyPI when this task runs. `uv.lock` updates. Record the version in `DEVLOG.md`; later tasks call it "the pinned version". Keep `pydantic` and `typer` pinned with `==`; if `uv` moves them, the pins in `pyproject.toml` follow what `uv` resolved.
- [x] **Errors** in `src/review_agent/errors.py`, each a `ReviewAgentError` taking a message: `RoundRefusedError`, `WorkspaceError`, `SetupFailedError`, `WorkerError`, `OwnReviewError`, `ChecksFailedError`, `CommandDirectoryError`.
- [x] **Success criteria**:
  - [x] The four checks pass, `import squadron` works under `uv run`, and `uv run sq --help` exits 0.

**Commit**: `chore: add squadron-ai pin and slice 101 error types`

### Task 2: CommandRunner working directory, stdin and group kill
**Effort**: 3/5
**Objective**: `CommandRunner.run` and `SubprocessCommandRunner` as D10 states, plus the replaying runner.

- [x] **Signature** `run(argv, *, timeout, env=None, cwd=None, stdin_text=None)` on the protocol and the subprocess runner.
  - [x] A `cwd` that is not a directory raises `CommandDirectoryError` naming it, before the child starts.
  - [x] `stdin_text` is written as UTF-8 to an unnamed temporary file (`tempfile.TemporaryFile`), rewound and passed as the child's stdin, so the child reads it to end of file. No stdin pipe and no `communicate(input=...)`: the wait below calls `communicate` repeatedly, and on Python 3.12 a later call raises `ValueError` when given `input` again and stops writing the rest when not given it. Without `stdin_text`, stdin stays empty as today.
  - [x] The child leads its own process group through the existing `start_new_session=True`, which makes it a session and group leader, so `os.killpg(child.pid, ...)` reaches the group. Do not also pass `process_group=0`: `setsid` followed by `setpgid` fails with `PermissionError` (EPERM), and every command would fail to start.
  - [x] The wait polls. It calls `child.communicate(timeout=...)` in short slices (one named constant) until the overall timeout; repeating the call after `TimeoutExpired` loses no output. When a slice expires and `child.poll()` shows the direct child has exited, the group is killed and the rest of the output is collected with `child.communicate(timeout=REAP_TIMEOUT_SECONDS)`. If that also raises `TimeoutExpired` (a process that left the group still holds the pipes), take the timeout path: `_kill_and_reap` closes the streams and `CommandTimedOutError` is raised. `TimeoutExpired` never escapes the runner. A single `communicate` call is not enough: it returns only when both pipes close, so a background process that inherited them would hold it until the timeout.
  - [x] However the command ends (normal exit as above, timeout, any exception during the wait, `KeyboardInterrupt` re-raised afterwards) the group is killed. A `ProcessLookupError` is ignored, with a comment saying a finished group is expected.
  - [x] `_kill_and_reap`'s last `child.wait()` gets `REAP_TIMEOUT_SECONDS` (one constant); on expiry it logs and returns.
- [x] **`tests/support/replaying_runner.py`**: `run` takes `cwd` and `stdin_text`, `RecordedCall` records both, and `ExpectedCall.error` also accepts `CommandOutputError` and `CommandDirectoryError`. Its own tests in `tests/test_replaying_runner.py` cover the two new fields and the two new errors.
- [x] **Success criteria**:
  - [x] The four checks pass; every existing runner caller still works unchanged.

### Task 3: Tests for CommandRunner
**Effort**: 2/5

- [x] **`tests/test_process.py`** gains, with real processes:
  - [x] `cwd` is honoured; a missing `cwd` and a file given as `cwd` raise `CommandDirectoryError`.
  - [x] `stdin_text` reaches the child, including non-ASCII text; several megabytes arrive whole in a child that starts reading only after several wait slices have passed.
  - [x] A background process left in the group after a normal exit (a shell that starts a long `sleep` in the background and prints) is killed, and the call returns promptly, well under the sleep (assert a bound). The same with output from the direct child larger than a pipe buffer.
  - [x] A background process started in its own session that holds the pipes: the call raises `CommandTimedOutError` within the reap bound (patched small). The test kills that process in its cleanup.
  - [x] An interrupt during the wait (raise `KeyboardInterrupt` from the wait through a monkeypatch, with a comment saying why) kills the group and re-raises.
  - [x] The reap bound: SIGKILL cannot be ignored, so patch `os.killpg` to do nothing, start a child that outlives the patched bound, and assert `_kill_and_reap` returns after `REAP_TIMEOUT_SECONDS` (patched small) and logs. The test kills the child itself in its cleanup.
- [x] **`tests/load/test_subprocess_output_load.py`** gains a case with a large `stdin_text` (several megabytes) echoed back, asserting it finishes within its bound.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add cwd, stdin and process-group kill to CommandRunner`

### Task 4: URL parser refuses `.` and `..`
**Effort**: 1/5
**Objective**: No path under the state directory is built from a dot component (design Component Structure, `target.py`).

- [x] **`parse_pull_request_url`** raises `TargetError` when the owner or the repository is `.` or `..`. The regular expression's other behaviour is unchanged.
- [x] **`tests/test_target.py`**: parametrized cases for owner `.`, owner `..`, repository `.`, repository `..`; a name such as `a.b` still parses.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 5: Configuration keys
**Effort**: 3/5
**Objective**: The new keys and `WorkerConfig` (design D1).

- [x] **`WorkerConfig`** (Pydantic, `extra="forbid"`, own file): `profile` and `model` non-empty strings, `timeout_seconds` an integer of 1 or more, all required.
- [x] **`RepositoryConfig`** gains: `round_limit` (int, 1 or more), `checks` (list of one or more commands), `command_timeout_seconds` (int, 1 or more), `worker` (`WorkerConfig`), all required; `setup` and `own_review` (a command or none).
  - [x] A command is a non-empty list of non-empty strings; never a shell string.
  - [x] In `own_review`, only `{worktree}`, `{head}` and `{change}` are allowed; any other `{name}` is a validation error naming the placeholder. One constant holds the three names. Other commands are not scanned.
  - [x] Missing keys are reported by the existing load-time error machinery naming each key in TOML form, with no defaults.
- [x] **Update slice 100's tests** so they load: `tests/test_config.py` (`VALID`), `tests/test_cli.py` (`CONFIG`), `tests/test_review_state.py` (`CONFIG`), `tests/test_findings_report.py` (`RepositoryConfig(...)`).
- [x] **Success criteria**:
  - [x] The four checks pass; `findings` still works on a configuration holding the new keys.

### Task 6: Tests for the configuration keys
**Effort**: 2/5

- [x] **`tests/test_config.py`**, each case a real TOML file under `tmp_path`:
  - [x] A full section loads; one without `setup` and `own_review` loads and gives none for both.
  - [x] Each of `round_limit`, `checks`, `command_timeout_seconds`, `worker` missing, and each of the three `worker` keys missing: a `ConfigError` naming the path and the key.
  - [x] `round_limit = 0`, `checks = []`, an empty command, a command holding an empty argument, a command given as a string, a zero timeout, an unknown `worker` key, an unknown placeholder in `own_review`.
  - [x] `{worktree}`, `{head}`, `{change}` in `own_review` load; a `{name}` in a check does not fail.
  - [x] A slice 100 style section (only `reviewers`) fails naming every missing key.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add round, command and worker configuration keys`

### Task 7: Pull-request fields
**Effort**: 2/5
**Objective**: `is_cross_repository` and `viewer_permission` from the host (design D2, "Reading the two fields").

- [x] **`RepositoryPermission`** (`StrEnum`, own file in `host/port/`) with GitHub's values; **`PullRequest`** gains `is_cross_repository: bool` and `viewer_permission: RepositoryPermission | None`, no defaults.
- [x] **Response models**: `HeadRepositoryNode` (own file in `host/github_responses/`) with `viewerPermission`; `PullRequestNode` gains `isCrossRepository` and `headRepository: HeadRepositoryNode | None`. `to_pull_request` maps them, giving none when the head repository or its permission is null.
- [x] **Query**: the pull-request query gains `isCrossRepository headRepository { viewerPermission }` inside the pull-request node.
- [x] **Fixture and callers**: record `tests/fixtures/github/pull-request.json` again with the new query, a live `gh api graphql` call made the way slice 100 recorded its fixtures; every test that builds a `PullRequest` (`tests/test_findings_report.py` builds one positionally) passes the two fields.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 8: Tests for the pull-request fields
**Effort**: 1/5

- [x] **`tests/test_github_responses.py`** and **`tests/test_github_host.py`**: the re-recorded fixture maps to the right fields; a null `headRepository`, a null `viewerPermission`, each permission value, and `isCrossRepository` true all map as D2 says. `tests/test_github_queries.py` asserts the query text contains the new fields.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read fork and permission fields of a pull request`

### Task 9: Refusals
**Effort**: 3/5
**Objective**: `check_round_can_start` and `before_findings` (design D2, Data Flow step 1).

- [x] **`round/check_round_can_start.py`** with the signature in API Contracts, raising `RoundRefusedError` for the first of the seven conditions in D2's order, each message naming the cause. No round record means zero rounds, and so does a record whose `rounds` is empty: refusals 6 and 7 do not hold, and the last round is never indexed without one.
  - [x] Refusal 2 compares logins with `login_in` from `logins.py`, never `==`; an `author_login` of `None` (a deleted account) is refused.
- [x] **`read_review_state`** gains `before_findings` (that signature, or `None`), with `None` as its default so the existing callers in `cli.py` and `tests/test_review_state.py` need no change. It is called after the comments are read and the round record looked up, before the threads are read.
- [x] **Success criteria**:
  - [x] The four checks pass; `findings` behaves as before.

### Task 10: Tests for refusals
**Effort**: 2/5

- [x] **`tests/test_round_refusals.py`**, parametrized: each of the seven refusals alone and its message; the first-match order when two hold; permissions `ADMIN`, `MAINTAIN`, `WRITE` allowed and `READ`, `TRIAGE`, none refused; a record with one round under the limit allowed, at the limit refused; no round record and a record with `rounds: []` allowed; an author differing from the operator only in case allowed, no author refused.
- [x] **`tests/test_review_state.py`**: with the replaying host, the hook runs after the round-record lookup and before the threads query (assert call order), a hook that raises stops the thread query, and none skips it.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add round refusals and before_findings hook`

### Task 11: Isolated environment
**Effort**: 2/5
**Objective**: `build_isolated_env` and the shared `gh` constant (design D4).

- [x] **Move `GH_ENV_OVERRIDES`** to one module under `process/` that `host/github.py` and the workspace both import; slice 100's behaviour is unchanged.
- [x] **`workspace/build_isolated_env.py`** with the API Contracts signature, returning exactly the D4 keys: the copied names when set in the parent, `GH_CONFIG_DIR`, the three `gh` overrides, and the six git entries. The name list is one constant. The null device comes from `os.devnull`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 12: Tests for the isolated environment
**Effort**: 2/5

- [x] **`tests/test_isolated_env.py`**: against a parent holding `GH_TOKEN`, `GITHUB_TOKEN`, `GH_ENTERPRISE_TOKEN`, `SSH_AUTH_SOCK`, its own `GH_CONFIG_DIR` and an unrelated variable, the result's keys equal the exact expected set and `GH_CONFIG_DIR` is the given directory. A name unset in the parent is absent. Proxy names in both cases and the certificate names are copied.
- [x] **A real child** run with the environment (`git config --get-all credential.helper`) prints one empty value and nothing else.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add isolated environment for the worktree`

### Task 13: Workspace constants and git argument builder
**Effort**: 2/5
**Objective**: `state_dir()` and the one place git argument lists are built (design D3, D9, State Management).

- [x] **`workspace/state_dir.py`**: `$XDG_STATE_HOME/review-agent` when the variable is an absolute path, otherwise `~/.local/state/review-agent`. The parent environment is passed in, not read from `os.environ` inside.
- [x] **Constants**: `GIT_NETWORK_TIMEOUT_SECONDS = 600`, `GIT_LOCAL_TIMEOUT_SECONDS = 60`, the commit identity (`review-agent`, `review-agent@localhost`), the minimum git version (2.32).
- [x] **`build_git_args`**: one function every git call in the workspace package goes through. It prefixes `git -c core.hooksPath={null device} -c core.fsmonitor=false`, and for `clone` and `fetch` only adds `-c credential.helper= -c credential.helper=!gh auth git-credential`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 14: Tests for state directory and git arguments
**Effort**: 1/5

- [x] **`tests/test_workspace_args.py`**: `state_dir` for an absolute `XDG_STATE_HOME`, a relative one (ignored), an empty one and none. For several subcommands, the two `-c` settings are present; the credential settings appear for `clone` and `fetch` only.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add state directory and git argument builder`

### Task 15: Clone snapshot
**Effort**: 3/5
**Objective**: `CloneSnapshot` (design D8, "The clone snapshot").

- [x] **`workspace/clone_snapshot.py`**: a frozen dataclass holding the worktree's `HEAD` and detached flag, every ref (`git for-each-ref`), the bytes of `config`, and the names and contents of files in `hooks`, `info` and `objects/info`. A missing directory is an empty listing. Files are read before the git parts.
- [x] **Capture and compare**: a capture function using git through `build_git_args` with the isolated environment; a compare function returning the list of what changed, each named (for example `refs`, `config`, `hooks/{name}`), with an option to leave out the worktree's `HEAD` and detached flag. An `OSError` or failing git call is a `WorkspaceError` naming the path.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 16: Tests for the clone snapshot
**Effort**: 2/5

- [x] **`tests/test_clone_snapshot.py`** with a real bare clone: unchanged gives no difference; a new ref, a changed `config`, an added hook, an added `info/exclude` line and an added file under `objects/info` each name their difference; a missing `hooks` directory is an empty listing; a commit on the detached head differs with `HEAD` compared and does not with it left out.
- [x] **Success criteria**:
  - [x] The four checks pass.

  Note: the group kill also ignores `PermissionError`, which macOS raises for a group of zombies (recorded in DEVLOG.md).

**Commit**: `feat: add clone snapshot`

### Task 17: Worktree
**Effort**: 3/5
**Objective**: `Worktree` and `Change` (design API Contracts, D3, D4, D9).

- [x] **`Change`** (`stat`, `diff`) and **`Worktree`** (`path`, `head_sha`, the runner, the isolated environment) in their own files.
  - [x] `run(argv, *, timeout, stdin_text=None)` runs in the worktree with the isolated environment and raises the runner's errors.
  - [x] `tree_id()` runs `git add --all` then `git write-tree`; `changed()` compares it with the head's tree. `read_change()` runs `git diff --cached {head}` with and without `--stat`.
  - [x] `snapshot_commit()` runs `git add --all`, `git write-tree`, `git commit-tree {tree} -p {head}` with the D9 identity variables added to the isolated environment, creating no ref; it returns the commit id.
  - [x] `clone_snapshot()` calls Task 15's capture.
  - [x] Every git method raises `WorkspaceError` only (D3 failures: non-zero exit with arguments and stderr, the runner's four errors including `CommandDirectoryError`, `OSError`), logged with `logger.exception` where an exception is caught. Each method runs with the worktree as its working directory; a worktree the worker deleted is therefore a `WorkspaceError`, not a traceback.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 18: Tests for the worktree
**Effort**: 2/5

- [x] **`tests/test_worktree.py`** with real git on a local repository and worktree:
  - [x] `run` uses the worktree as cwd and the given environment; stdin text arrives.
  - [x] `changed()` is false on a clean tree, true after a modified file and after an untracked file; a file ignored by `.gitignore` is not a change.
  - [x] `read_change` after `tree_id()` shows a modified and an untracked file in the diff and the stat.
  - [x] A tracked file that is not UTF-8 in the change raises `WorkspaceError`.
  - [x] `snapshot_commit` works with no git identity configured (isolated environment), leaves `HEAD` and every ref unchanged, and its commit's parent is the head and its tree holds the change.
  - [x] A failing git call raises `WorkspaceError` carrying its stderr.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add worktree with change reading and snapshot commit`

### Task 19: Workspace lock, directories and git version
**Effort**: 3/5
**Objective**: The first half of `Workspace.open_worktree` (design D3: Directories, Lock, git version; D4: `isolation/gh`).

- [x] **`Workspace`** (own file) with the API Contracts constructor; `open_worktree(pull_request)` is a context manager (`contextlib.contextmanager` over a private generator is fine).
  - [x] Creates the state directory with its parents, then takes an exclusive non-blocking `flock` on `lock`, held to the end of the block. A held lock is a `WorkspaceError` saying a run is in progress; an `OSError` names the path.
  - [x] Runs `git --version` once through `build_git_args` and raises `WorkspaceError` for a version older than the minimum, or one it cannot parse.
  - [x] Empties and recreates `isolation/gh`, builds the isolated environment (Task 11), and creates `clones/`, `worktrees/` parents when first needed.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 20: Tests for lock, directories and version
**Effort**: 2/5

- [x] **`tests/test_workspace_lock.py`**: a first run with no state directory creates it with parents; the lock held by another real process (a subprocess holding `flock`) raises a `WorkspaceError` about a run in progress and touches nothing else; the lock is released after the block, including on an exception; `isolation/gh` is emptied (a leftover file is gone); an old git version (replaying runner) and unparsable output raise `WorkspaceError`; an unwritable state directory raises `WorkspaceError` naming the path.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 21: Workspace clone and refresh
**Effort**: 3/5
**Objective**: The clone and fetch half (design D3: Clone, Refresh, Which environment each git call gets; D8: marker at start).

- [x] **Marker**: when `{repository}.in-use` exists, delete the clone and the marker before anything is fetched (D8). Then create the marker's parent directory (it is the clone's, absent on a first run) and write the marker, before the clone or the fetch starts, so a run killed during either is remade by the next run (D8).
- [x] **Clone** when absent: `git clone --bare {clone_url_for(ref)}` into a temporary directory beside the clone path, renamed into place when finished; a temporary directory left by a killed clone is removed first. Runs with the parent's environment and the credential settings, with `GIT_NETWORK_TIMEOUT_SECONDS`.
- [x] **Refresh**: `git fetch origin +refs/pull/{number}/head:refs/review-agent/pull/{number}` (same environment rules). A failed fetch is a `WorkspaceError` naming the clone path and saying it can be deleted. The fetched commit (`git rev-parse` on the ref, isolated environment) must equal `pull_request.head_sha`, else a `WorkspaceError` asking to run again.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 22: Tests for clone and refresh
**Effort**: 3/5

- [x] **`tests/test_workspace_clone.py`**: build a local origin repository with a commit and `refs/pull/1/head`; `clone_url_for` returns its path.
  - [x] First run clones; a second run refreshes the existing clone and sees a new commit on the pull ref.
  - [x] A leftover temporary clone directory is removed and the clone succeeds.
  - [x] A failed fetch (origin removed) raises `WorkspaceError` naming the clone path.
  - [x] A head that does not match `pull_request.head_sha` raises `WorkspaceError` asking to run again.
  - [x] A marker present at start deletes the clone and makes it again before fetching (a marker file and a planted extra ref prove it).
  - [x] The marker file exists while `clone` runs and while `fetch` runs (the recording wrapper checks for it at each call), and a marker left by a run killed at that point makes the next run remake the clone.
  - [x] Using a recording runner wrapper over the real runner: only `clone` and `fetch` receive the parent environment, every git call carries the two `-c` settings (Technical Requirements).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 23: Workspace worktree, marker and exit comparison
**Effort**: 3/5
**Objective**: The rest of `open_worktree` (design D3: Worktree, Leftover, Removal, Failures; D8: Per run).

- [x] **Worktree**: `git worktree prune`, then `git worktree add --detach {path} {head_sha}`; no branch is created. A directory already at the path: `git worktree remove --force` with its exit code ignored (comment: the path may not be registered), then the directory removed if it remains.
- [x] **Snapshot**: take the snapshot after the refresh (the marker was written before it, Task 21), then yield a `Worktree`.
- [x] **End of the run, however it ended** (success, exception, `KeyboardInterrupt`), including a failure before the yield (clone, fetch, head mismatch, `git worktree add`). Everything after the lock is taken is under `try`/`finally`. Once this run has written the marker, the steps below run in this order, and each is attempted even when an earlier one failed:
  1. Compare the snapshot leaving out the worktree's `HEAD`, when one was taken. A difference, or a snapshot that cannot be read (the worker may have made `config` a directory or broken a ref, so capture raises `WorkspaceError`), deletes the clone and logs at `ERROR`, raising nothing for it. After a failure before the snapshot there is nothing to compare.
  2. Delete the worktree directory, if there is one, with a plain directory removal and no git call, so a deleted or altered clone cannot make it fail; the next run's `git worktree prune` drops the registration.
  3. Remove the marker, only after any deletion of the clone has finished. When that deletion failed, the marker stays.
  4. Release the lock. It is also released when the run failed before writing its marker, and then no marker is touched.
  Every failed step is logged. When the block is already raising, its error propagates; otherwise the first step failure is raised as `WorkspaceError`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 24: Tests for worktree lifecycle
**Effort**: 3/5

- [x] **`tests/test_workspace_worktree.py`**, real git on local repositories:
  - [x] The worktree exists at the head during the block and is gone after; no branch exists in the clone; the marker exists during and is gone after.
  - [x] A leftover worktree directory (registered and unregistered) is replaced.
  - [x] Each of a new ref, a changed `config`, an added hook, `info` and `objects/info` changes during the block deletes the clone afterwards and logs at `ERROR` (use `caplog`); a commit on the detached head does not.
  - [x] A snapshot that cannot be read at the end (the worker made `config` a directory) deletes the clone, the worktree directory is still removed, and the marker is removed only after the clone is gone.
  - [x] A worker that deletes its own worktree directory during the block: the next git method raises `WorkspaceError`, and the end of the block still cleans up.
  - [x] The same cleanup happens when the block raises and on `KeyboardInterrupt`; the block's error is the one raised.
  - [x] A removal failure while the block is raising is logged and does not replace the block's error.
  - [x] A failed worktree directory removal at the end still removes the marker and releases the lock.
  - [x] A failure before the yield (a failed fetch, a head that does not match, a failed `git worktree add`) leaves no marker, no worktree directory and a free lock.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add workspace with lock, bare clone and worktree`

### Task 25: Worker child
**Effort**: 4/5
**Objective**: `worker/` models and `worker/child.py` (design D7, "The seam for tests", "The stream").

- [x] **Read Squadron at the pinned version first**: under the installed package read `pr/composer.py`, `tools/effective.py`, `providers/sdk/tool_names.py`, the profile and provider lookups the composer uses, and `cli/commands/review.py` and `review/git_utils.py` for D9's facts. Record each fact that differs from the design in `DEVLOG.md`, and correct the names in this task to the installed ones.
- [x] **`worker/__init__.py`** exports `Worker`, `ProcessWorker`, the models and the answer and prompt functions as they are built, and imports neither `child` nor Squadron nor Typer.
- [x] **`WorkerRequest`** (`profile`, `model`, `prompt`) and **`WorkerResponse`** (`final_message`), Pydantic, own files.
- [x] **`worker/child.py`**:
  - [x] `LoadedProvider`, a frozen dataclass of `profile` (Squadron's `ProviderProfile`) and `provider` (`AgentProvider`), is defined in `child.py`, the one module that may name Squadron types.
  - [x] `load_provider(profile_name)` returns it and is the one function calling Squadron's profile and provider lookups: `get_profile`, then `ensure_provider_loaded`, then `get_provider`, as `composer.py` does.
  - [x] `run_agent(request, worktree, load_provider)` builds the `AgentConfig` with its three required fields (`name`, a constant; `agent_type` and `provider`, both the profile's provider), `base_url` from the profile, and the D7 values (`model`, `cwd`, `use_default_system_prompt=True`, worker `instructions`, `setting_sources=[]`, `permission_mode="bypassPermissions"`, credentials plus `"hooks": []` and `"mode": "client"`, `allowed_tools` from `resolve_effective_tools(...)` over the one-entry mapping for `sdk`).
  - [x] It awaits `provider.create_agent(config)` and sends the prompt as a `Message` (`sender`, `recipients=[config.name]`, `content`, `message_type=MessageType.chat`).
  - [x] An unsupported provider type, a non-none reason, or an empty tool list raises an error naming it.
  - [x] Reads `agent.handle_message(...)` to its end, calls `agent.shutdown()` in a `finally`, and returns the last non-blank prose message (`sdk_type` not `result`, `tool_use`, `tool_result`).
  - [x] No Squadron import at module top level: `python -m` would run it before `main` redirects file descriptor 1. Each is inside a function, or under `TYPE_CHECKING` for annotations.
  - [x] `main`: reads `sys.stdin.buffer` as UTF-8, points file descriptor 1 at stderr before importing Squadron and keeps the original for the one write of the UTF-8 JSON `WorkerResponse`; catches any exception from the Squadron call, logs with `logger.exception`, exits 1 (process boundary, commented).
  - [x] A watchdog thread compares `os.getppid()` with its start value every second and kills the child's own process group when it differs.
  - [x] The worker's `instructions` text is one constant in `worker/prompt.py`, exactly the text below. Task 32 adds the prompt builders beside it; each prompt supplies the findings, the thread ids and the answer's shape.

    > You are working in a git worktree that holds a pull request's branch; your current directory is that worktree. Each finding in the prompt is a review comment on the pull request. For each one, decide whether it is correct. When it is correct, edit the files in this worktree to fix it. When it is not correct, change nothing for it. When only a person can decide, say so. Do not run `git commit`, `git push` or `git checkout`, do not create branches, and do not change anything outside this directory. When you have finished, end your final message with the one JSON document the prompt describes, using exactly the thread ids the prompt lists.
- [x] **Success criteria**:
  - [x] The four checks pass.

  Note: the child also skips `rate_limit_event` messages as non-prose (DEVLOG.md).

### Task 26: Tests for the worker child
**Effort**: 3/5

- [x] **`tests/test_worker_child.py`** through `run_agent` with a stub `load_provider` and stub agent:
  - [x] The `AgentConfig` holds each D7 value; the tool list is the `sdk` mapping's.
  - [x] The final message is the last non-blank prose message; `result`, tool and blank messages are skipped.
  - [x] `shutdown` is called when the stream raises, and the exception propagates.
  - [x] A non-ASCII prompt arrives intact through `main`'s stdin reading. `main` runs in a child process (a small harness that replaces `load_provider` with a stub, calls `main`, and gets the request on its real stdin), because `main` repoints file descriptor 1, which pytest owns in-process.
  - [x] An unsupported provider type and an emptied tool list raise.
  - [x] A child started from a parent process (the harness above) whose parent is then killed: the child's process group ends within a few seconds. The parent starts the child with `start_new_session=True`, as `worktree.run` does, so the watchdog's group kill cannot reach pytest.
  - [x] Importing `review_agent.worker.child` in a fresh interpreter loads no `squadron` module.
  - [x] A test imports every Squadron name `child.py` uses, so a version bump that renames or removes one fails loudly.
- [x] **`tests/test_worker_imports.py`**: every source file under `src/` is read and only `worker/child.py` imports `squadron`; importing `review_agent.worker` in a fresh interpreter loads neither `squadron` nor `typer`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 27: Run the child by hand and record a final message
**Effort**: 2/5
**Objective**: Prove the child works with the `sdk` profile in a small environment, as the design's Mitigation asks.

- [x] **Scratch repository** under the scratchpad directory with one file and one invented finding in a hand-written prompt that asks for the D6 JSON format. Run `[sys.executable, "-I", "-m", "review_agent.worker.child"]` with `cwd` the scratch repository, the environment from `build_isolated_env`, and a `WorkerRequest` on stdin, with the `sdk` profile and the model named in the configuration example of D1.
- [x] **Record** the returned `final_message` verbatim as `tests/fixtures/worker/final-message.txt`, and note in `DEVLOG.md` the profile, model, date and Squadron version.
- [x] **Success criteria**:
  - [x] The child exits 0, the scratch file was edited, and the fixture holds a message with a JSON document.
  - [x] No worktree process remains (`pgrep -f review_agent.worker.child` prints nothing).

If the child fails because something is missing from the environment, add that name to D4's list in the design and `build_isolated_env` with its test, and run again; do not work around it in the child.

**Commit**: `feat: add worker child process and recorded final message`

### Task 28: Worker protocol and ProcessWorker
**Effort**: 2/5
**Objective**: The parent side of the worker (design D7 Parent and Failure, API Contracts).

- [x] **`Worker`** protocol (own file) as in API Contracts; **`ProcessWorker`** (own file) builds a `WorkerRequest` from the config's `profile` and `model` and the prompt, runs `[sys.executable, "-I", "-m", "review_agent.worker.child"]` through `worktree.run` with `worker.timeout_seconds`, and parses stdout as a `WorkerResponse`.
  - [x] A non-zero exit, or stdout that is not a `WorkerResponse`, raises `WorkerError` carrying the end of stderr.
  - [x] `CommandStartError`, `CommandTimedOutError`, `CommandOutputError` and `CommandDirectoryError` are each logged with `logger.exception` and raised as `WorkerError` from the original. Nothing else is raised.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 29: Tests for ProcessWorker
**Effort**: 2/5

- [x] **`tests/test_process_worker.py`** with the replaying runner: the argv, timeout, and stdin JSON (profile, model, prompt) passed; the final message returned; a non-zero exit, a bad response and an empty stdout each raise `WorkerError` with the stderr end; each of the four runner errors becomes a `WorkerError` whose `__cause__` is the original; the recorded call carries the worktree as `cwd` and D4's isolated environment exactly.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add ProcessWorker`

### Task 30: The worker's answer
**Effort**: 3/5
**Objective**: `WorkerAnswer`, `FindingAnswer`, `AnswerReading`, `read_answer`, `validate_answer` (design D6).

- [x] **Models** (own files): `FindingAnswer(verdict, reply)` with slice 100's `Verdict`; `WorkerAnswer` the whole document, a model with one field `findings` that maps thread id to `FindingAnswer` (D6), so a document `{"findings": {...}}` validates and the key `findings` is never read as a thread id; `AnswerReading` holds the answer or none and the reasons.
- [x] **`read_answer(message, findings, changed)`** raises nothing: tries fenced blocks last to first whatever the info string, then the text from the first `{` to the last `}`; the first candidate that parses and validates is the document; unknown keys ignored; when nothing validates the reason carries the parser's or validator's message for the last candidate.
- [x] **`validate_answer(answer, findings, changed)`** returns reasons for: a finding with no entry; an entry for an unknown thread id; an empty or whitespace reply; a `fixed` verdict when the worktree did not change; a changed worktree with no `fixed` verdict.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 31: Tests for the answer
**Effort**: 3/5

- [x] **`tests/test_worker_answer.py`**, parametrized:
  - [x] The recorded final message from Task 27 reads as a valid answer when the findings and `changed` match its content (build the findings from its thread ids).
  - [x] Each way of finding the document: one fenced block, a block after the JSON, a block with an unusual info string, two blocks where only the first is valid, no fence with surrounding prose, unknown extra keys.
  - [x] Nothing parses: the reason carries the message; the answer is none.
  - [x] Each `validate_answer` reason alone, and an all-valid answer with no reasons.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read and validate the worker's answer`

### Task 32: Prompts
**Effort**: 3/5
**Objective**: `worker/prompt.py`, the four prompts and `FEEDBACK_OUTPUT_LIMIT` (design D5).

- [x] **`FEEDBACK_OUTPUT_LIMIT = 20000`**; a function cutting text to its last that many characters with a line saying it was cut.
- [x] **Four prompt builders**: the first answer, the retry (previous answer plus the invalid message and reasons), after the own review (review output and the current answer), after failed checks (each failed check's command and cut output, and the current answer). All carry every finding in full: thread id, path, line when present, outdated flag, trusted comments only (author and body). Pull-request title and description are not given.
- [x] **Every prompt after the first** says the worktree already holds the edits made so far, that the worker must look at `git diff` before changing anything, and must not apply a fix a second time.
- [x] **Answer format**: each prompt lists the real thread ids and says the answer must use exactly those; no example thread id, reply or path appears anywhere in the texts. The shape is described in words: one JSON object with a `findings` key whose value has one entry per listed thread id, each entry holding `verdict` (one of `fixed`, `rejected`, `needs_person`) and `reply` (the text to post on that thread).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 33: Tests for prompts
**Effort**: 2/5

- [x] **`tests/test_worker_prompt.py`**: an untrusted comment's text appears in no prompt; each later prompt contains the earlier-edits sentence and the first does not; output over the limit is cut to its end with the cut line; each prompt lists exactly the round's thread ids; the retry carries the reasons; the failed-checks prompt carries every failed check; the texts contain no thread id other than the ones passed in.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add worker prompts`

### Task 34: Round commands
**Effort**: 3/5
**Objective**: `CommandOutcome` and the functions that run the setup command, the own review and the checks (design D9, D11, Data Flow steps 4-5).

- [x] **`CommandOutcome`** (own file): arguments, `exit_code`, `problem`, output end, which run it was. A failed outcome has a non-zero exit or a problem.
- [x] **A shared runner function** runs one command through `worktree.run` with `command_timeout_seconds`:
  - [x] Just before the command it takes `worktree.tree_id()` as that command's baseline and then captures `worktree.clone_snapshot()` (each command has its own of both, D8).
  - [x] When the command returns it compares a new snapshot with that one first (Task 15's compare, `HEAD` included), then the tree with the baseline. A clone change is raised at once as the caller's error naming it (`SetupFailedError`, `OwnReviewError` or `ChecksFailedError`); nothing later runs and the command has no outcome. A tree change is recorded, not raised: the outcome's `problem` names the command and the files, and it counts as failed (D8, D11).
  - [x] It catches the four runner errors, logs with `logger.exception`, and records the message as `problem` with no exit code; a comment says the outcome carries the failure to the report.
  - [x] It logs one `INFO` line when the command starts and one when it ends, with the exit code or the problem (D11 Progress).
- [x] **`run_setup`**: runs the configured command and returns its outcome, or returns none when none is configured; a failed outcome is a `SetupFailedError` carrying the command, the problem when there is one, and the output end.
- [x] **`run_own_review`**: `snapshot_commit()`, then the configured arguments with `{worktree}`, `{head}`, `{change}` replaced; returns the `CommandOutcome`. Exit 0 or 2 (one constant) means it ran, and the outcome's cut output goes to the worker. For any other exit, or a problem, `prepare_round` records the outcome and then puts an `OwnReviewError` in `failure`; it does not raise it out (D11, Task 36).
- [x] **`run_checks`**: runs every check whether or not earlier ones failed, appending each outcome, as its command returns, to a list the caller passes in, so an error raised by a later check keeps the earlier outcomes in the report.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 35: Tests for round commands
**Effort**: 3/5

- [x] **`tests/test_round_commands.py`** with a real worktree and small real commands (`sh -c`, `python -c`):
  - [x] Setup absent returns none; setup exit 0; non-zero raises `SetupFailedError` naming the command and output end.
  - [x] A command that writes a tracked or unignored file gives a failed outcome whose `problem` names the command and the files, and a later command is compared with the tree after that one; one writing an ignored file does not.
  - [x] A clone snapshot change after a command raises its step's error naming what changed (the command edits the clone's `config`), and no later command runs.
  - [x] Own review: placeholders replaced (a script prints its arguments); the outcome is returned in every case, exit 0 and 2 are accepted by the one constant, exit 1 and 3 and a timeout are not (Task 37 asserts the `OwnReviewError`).
  - [x] Checks: all run when the first fails; a timeout, a missing program and non-UTF-8 output each give an outcome with `problem` and count as failed.
  - [x] Through a recording wrapper over the real runner: every command's recorded `env` is D4's environment exactly and its `cwd` is the worktree; the start and end `INFO` lines of each command are logged (`caplog`).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add setup, own review and check runners`

### Task 36: prepare_round
**Effort**: 4/5
**Objective**: `prepare_round` and `PreparedRound` (design Data Flow step 5, D8, D11).

- [x] **`PreparedRound`** (own file): the answer in use or none, whether the worktree changed, the change or none, every command outcome, the worker calls in order (each a `WorkerCallReason`, a `StrEnum` in its own file: answer, retry, after own review, after failed checks; recorded when the call starts, and their number is the call count), notes, and `failure` (`WorkerError | OwnReviewError | ChecksFailedError | WorkspaceError | None`).
- [x] **`prepare_round(findings, repository, worktree, worker)`** per Data Flow step 5:
  - [x] Call the worker; read the answer; one retry with the retry prompt when invalid; still invalid is a `WorkerError` listing the reasons. Each worker call logs one `INFO` line when it starts and one when it ends (`worker: call 1`, D11 Progress).
  - [x] Just before every worker call, capture `worktree.clone_snapshot()`; when the call returns, compare a new one with it before reading the worktree. A difference is a `WorkerError` naming it.
  - [x] The round's outcome list is created first and passed to `run_checks`, and the own review's outcome is appended to it, so `PreparedRound` holds every outcome recorded before a failure.
  - [x] Only when the worktree changed and an own review is configured (in every other case there is no own review and no worker call for it): run the own review once and record its outcome in the round's outcomes first. An exit other than 0 or 2, or a problem, then sets `failure` to an `OwnReviewError` and stops. When the review ran, call the worker with its output; a valid new answer replaces the current, an invalid one is dropped and noted, with no retry.
  - [x] Run every check whether or not the worktree changed. Any failure: call the worker with every failed check, take a valid new answer as above, run every check again; a second failure is a `ChecksFailedError` naming the checks.
  - [x] Validate the answer in use against the worktree as it now is (`WorkerError` when invalid), then read the change.
  - [x] Catch the four failure types where a step raises them, put the first in `failure`, and stop; later steps do not run, the checks included.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 37: Tests for prepare_round
**Effort**: 4/5

- [x] **`tests/support/scripted_worker.py`**: a `Worker` that returns scripted messages and runs scripted edits in the real local worktree, recording its prompts.
- [x] **`tests/test_prepare_round.py`**, each asserting the worker call count:
  - [x] No change, all `rejected`: 1 call, no own review, checks run once.
  - [x] A fix: own review runs, its output reaches the worker (a call count of 2), checks pass.
  - [x] Invalid first answer then valid: 2 calls, the retry prompt carries the reasons; invalid twice: `failure` is a `WorkerError`.
  - [x] Failing checks then passing after the worker's edit: a call after the failed checks, all checks run twice; failing twice: `ChecksFailedError` naming the checks.
  - [x] A dropped invalid answer after the own review is noted and the earlier answer is kept.
  - [x] An own review exit code of 1 and a worker call that fails: each puts the right error in `failure`, records the own review's outcome when there is one, and runs no later step.
  - [x] A check that writes a tracked file: its outcome carries the problem, the failed-checks path runs (a worker call, then every check again), and a second failure is a `ChecksFailedError` naming it.
  - [x] A scripted worker that makes a commit on the detached head: `failure` is a `WorkerError` naming `HEAD`.
  - [x] A scripted worker that writes a tracked text file that is not UTF-8: `failure` is a `WorkspaceError` from reading the change.
  - [x] The `worker: call {n}` progress lines are logged (`caplog`).
  - [x] A second check that changes the clone's `config`: `failure` is a `ChecksFailedError` naming the change, and the first check's outcome is still in the `PreparedRound`.
  - [x] A worker that writes a clean filter into the clone's `config` makes the run fail with a `WorkerError` and the filter is never run (a marker file the filter would create does not exist).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add prepare_round`

### Task 38: run_dry_round
**Effort**: 3/5
**Objective**: `run_dry_round` and `DryRound` (design Data Flow, API Contracts).

- [x] **`DryRound`** (own file): `state`, unanswered `findings`, `setup` (`run_setup`'s outcome, or none), `prepared` or none.
- [x] **`run_dry_round(url, config_path, host, workspace, worker)`**:
  - [x] Step 1: `read_review_state(..., before_findings=check_round_can_start)`.
  - [x] Step 2: no unanswered findings returns a `DryRound` with `prepared` none, starting no git command and no worker.
  - [x] Steps 3-5: `workspace.open_worktree`, `run_setup`, then `prepare_round`, all inside the block so the worktree and lock are released however it ends. A setup failure is raised, not carried (D11).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 39: Tests for run_dry_round
**Effort**: 3/5

- [x] **`tests/test_run_dry_round.py`** with the replaying host (slice 100's fixtures), a `Workspace` whose `clone_url_for` gives a local repository, and the scripted worker:
  - [x] Nothing to answer: no worktree opened, no worker call, no git call.
  - [x] A full run returns a `DryRound` with the prepared round and the worktree gone afterwards.
  - [x] A refusal raises before the threads are read and before any clone.
  - [x] A setup failure raises `SetupFailedError` and the worker is not called.
  - [x] A `KeyboardInterrupt` raised by the worker leaves no worktree, no marker and no lock.
  - [x] The read-only guarantee for git: over a full run through Task 22's recording wrapper, no recorded git argument list contains `push`.
  - [x] The read-only guarantee for the host: `GitHubHost` over a replaying runner that expects exactly the calls `findings` makes (slice 100's queries) completes a full run with `assert_all_called` passing; any other `gh` call fails the runner.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add run_dry_round`

### Task 40: Report
**Effort**: 3/5
**Objective**: `respond_report.py` (design "Command output").

- [x] **`respond_report`**: a pure function turning a `DryRound` into text, with no I/O, following the Command output layout: the header lines, `Setup` (from `DryRound.setup`; the configured commands come from `state.repository`), `Worker` (the number of calls and the reason of each), `Own review`, `Checks` (each with its outcome, `none configured`, `not run (no change)` for own review only, or `not reached`; an outcome with a `problem` prints the problem where the exit code would be, and a step with no outcome after a failure prints `not reached`), numbered verdicts with path, line and URL and the full reply indented, `Change` (`none`, `not read`, or the stat and the full diff), and the `Would do` list.
  - [x] No change: no commit line. No verdict needing a person: the last line is `write the round record: finished`.
  - [x] Nothing to answer: `Findings  nothing to answer` and `Would do  write the round record: finished, nothing to do`.
  - [x] On a failure: verdicts and change when they exist, and `Would do  write the round record: handed to a person ({reason})`.
  - [x] Everything from the model, the commands or the host passes through `escape_control_characters`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 41: Tests for the report
**Effort**: 2/5

- [x] **`tests/test_respond_report.py`**: one case for each line form above, including each of the four step states for each of the three command lines, a failure after the worker started with `not reached` lines, and a reply and a diff holding an ESC character that come out escaped.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add respond report`

### Task 42: The respond command
**Effort**: 3/5
**Objective**: The CLI command (design Component Structure `cli.py`, Data Flow, D10 Ctrl-C, D11 Progress).

- [x] **`respond <url> --dry-run`** in `cli.py`: builds `GitHubHost`, `Workspace` (with the runner in the Typer context, `state_dir()`, a `clone_url_for` giving `https://{host}/{owner}/{repository}.git`, and the parent environment) and `ProcessWorker()` (it takes no runner: `Worktree.run` carries it), calls `run_dry_round`, prints the report, then raises `prepared.failure` when there is one.
  - [x] Without `--dry-run`: exit 1 with a message that only `--dry-run` exists yet, before anything is read from the host.
  - [x] Sets the `review_agent` logger level and its handler level to `INFO`.
  - [x] Ctrl-C prints no report; the top-level behaviour is Click's `Aborted!` with exit code 1.
- [x] **Success criteria**:
  - [x] The four checks pass; `uv run review-agent respond --help` shows `--dry-run`.

  Note: Typer 0.29.2 turns `KeyboardInterrupt` into `Exit(130)` with no message, so Ctrl-C exits 130, not `Aborted!` and 1; D10 and walkthrough step 7 corrected (DEVLOG.md).

### Task 43: Tests for the respond command
**Effort**: 2/5

- [x] **`tests/test_cli.py`** through Typer with the replaying runner (which fails on any `git` or child call): no `--dry-run` exits 1 with the message and no runner call; each refusal exits 1 with its message; nothing to answer exits 0 printing `nothing to answer` and the `Would do` line; an unconfigured repository is refused before any host call.
  - [x] With `run_dry_round` replaced through `monkeypatch` (these paths need a real clone otherwise; a comment says so): a prepared round prints its report and exits 0; a round whose `failure` is set prints the report on stdout, then the `error:` line, and exits 1; a `KeyboardInterrupt` from it prints no report and ends with `Aborted!` and exit 1; an `INFO` line logged by the replaced function reaches stderr (the level setting of Task 42).
- [x] **Success criteria**:
  - [x] The four checks pass.

  Note: tests are in `tests/test_cli_respond.py`; the Ctrl-C case asserts exit 130 and no report.

**Commit**: `feat: add respond command with --dry-run`

### Task 44: Scratch repository and pull request
**Effort**: 2/5
**Objective**: A real pull request with one unresolved thread from an allowed reviewer, for the live walkthrough. GitHub Actions' bot is the reviewer; the operator cannot be.

`{operator}` is the output of `gh api user --jq .login`; stop if it is empty. The repository is `{operator}/review-agent-scratch` on github.com, private. If it and its open pull request already exist, reuse them. Everything pushed in this task goes to that scratch repository only, never to this project's repository.

Write its files from a clone under the scratchpad directory and push over SSH. The `gh` token has no `workflow` scope, so creating the workflow file through the GitHub API is refused.

- [x] **Repository**: `gh repo create {operator}/review-agent-scratch --private`.
- [x] **Default branch `main`** with three files:
  - [x] `README.md`, one line saying it is a scratch repository for review-agent.
  - [x] `.gitignore` containing `__pycache__/`, so the walkthrough's check does not change the worktree's tree.
  - [x] `.github/workflows/review.yml` with exactly this content:

    ```yaml
    name: review
    on:
      pull_request:
        types: [opened]
    permissions:
      pull-requests: write
    jobs:
      comment:
        runs-on: ubuntu-latest
        steps:
          - env:
              GH_TOKEN: ${{ github.token }}
              REPO: ${{ github.repository }}
              PR: ${{ github.event.pull_request.number }}
              SHA: ${{ github.event.pull_request.head.sha }}
            run: |
              gh api "repos/$REPO/pulls/$PR/comments" \
                -f commit_id="$SHA" -f path=calc.py -F line=2 -f side=RIGHT \
                -f body="average divides by one more than the number of values, so the result is wrong."
    ```
- [x] **Branch `average`** adding `calc.py`, then `gh pr create` from it into `main`:

  ```python
  def average(values):
      return sum(values) / (len(values) + 1)
  ```
- [x] **The comment arrives**: the workflow run succeeds (`gh run watch`; on failure read `gh run view --log-failed`, correct the workflow, and open a new pull request, because it runs only when one opens).
- [x] **`DEVLOG.md`** records the pull request's URL.
- [x] **Success criteria**:
  - [x] The pull request is open, was opened by the operator, and has one unresolved thread on `calc.py`.

### Task 45: Live walkthrough
**Effort**: 3/5
**Objective**: Design walkthrough steps 1 to 8 against real hosts and a real model. `{pr}` is Task 44's URL. Each step's expected result is the design's. A step that fails because of this slice's code is a bug in this slice: fix it with a test, then run the step again.

- [x] **Step 1**: build, the four checks, `respond --help`.
- [x] **Step 2**: add a `github.com/cli/cli` section to `~/.config/review-agent/config.toml` (D1's example without `setup` and `own_review`); `respond https://github.com/cli/cli/pull/15081 --dry-run` prints an `error:` line saying the pull request is merged, exits 1, and creates no `clones/github.com/cli` directory.
- [x] **Step 3**: add the scratch repository's section: D1's example with `setup = ["python3", "--version"]`, `checks = [["python3", "-c", "import calc"]]`, no `own_review`, and `reviewers = ["not-yet-known"]`. Run `findings {pr}`. Its `Left out:` line names the thread's author; put that login in `reviewers`. If there is no such line, stop with an error. `findings {pr}` then shows one finding.
- [x] **Step 4**: `respond {pr} --dry-run` prints progress lines on stderr, one verdict and reply, the diff and the "would do" list, and exits 0.
- [x] **Step 5**: the head, the comment count and `findings` are as before step 4, `findings` shows `Round record  none`, and the worktree directory holds nothing.
- [x] **Step 6**: add D1's `own_review` line and run step 4 again: an `Own review` line with exit code 0 or 2, and a worker call after the own review (this needs a `fixed` verdict). If `sq review code` does not accept a commit that no ref points to, correct D9 and the code before going on.
- [x] **Step 7**: Ctrl-C, sent by a small script under the scratchpad directory. It starts `.venv/bin/review-agent respond {pr} --dry-run` (not through `uv run`, so the signal arrives once) with `start_new_session=True`, waits until `pgrep -f review_agent.worker.child` finds the worker, and sends `SIGINT` to that process group. Expected: exit code 130, no report, no worker process, and neither the worktree directory nor the `.in-use` marker.
- [x] **Step 8**: with `checks = [["false"]]`, the report has the verdicts and the diff and a `Checks` line saying `false` failed twice, then `error:` naming the check, exit 1.
- [x] **`DEVLOG.md`** records each step's result.
- [x] **Success criteria**:
  - [x] All eight steps gave the expected result.

### Task 46: Final validation
**Effort**: 1/5
**Objective**: Confirm the design's criteria that earlier tasks proved.

- [x] **Full checks**: the four checks pass with zero errors, and `uv.lock` is committed with the `squadron-ai` pin.
- [x] **Read-only guarantee**: Task 39's two read-only tests (no `gh` call beyond slice 100's queries, no `git push`) exist and pass.
- [x] **Import test**: `tests/test_imports.py` `MODULES` lists every new package.
- [x] **`DEVLOG.md`**: the facts that differed from the design (Task 25), the fixture's provenance (Task 27), and the walkthrough results (Task 45).
- [x] **Success criteria**:
  - [x] Every checkbox above is checked and the four checks pass.

**Commit**: `feat: complete slice 101 validation`
