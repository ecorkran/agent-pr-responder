---
docType: tasks
slice: one-person-per-instance-in-a-container
project: review-agent
lld: user/slices/105-slice.one-person-per-instance-in-a-container.md
dependencies:
- 103
projectState: 'Slices 100 to 104 complete and merged: `findings`, `respond`, `watch`,
  `end` and `report` run on a plain machine as the person''s own user. Slice 105 design
  written and revised (review: CONCERNS, resolved 20261201); the architecture already
  states where the sign-ins live in the container. No Dockerfile, no second OS user,
  no `run_as`.'
dateCreated: 20261201
dateUpdated: 20261202
status: complete
turns: 32
promptTokens: 2570798
cachedTokens: 2420347
cacheWriteTokens: 150399
completionTokens: 50469
durationSeconds: 508.5
costUsd: 2.697181
usageRounds: 1
pricedRounds: 1
usageByModel:
  claude-opus-5-5:
    rounds: 1
    costUsd: 2.6971813
    completionTokens: 50469
---

# Tasks: one-person-per-instance-in-a-container

## Context Summary

- Working on slice 105, `one-person-per-instance-in-a-container`. The design is `user/slices/105-slice.one-person-per-instance-in-a-container.md` ("the design"). D1 to D12, "Data Flow", "API Contracts", "Component Structure", "Interfaces Required", "Test Cases", "Success Criteria" and "Verification Walkthrough" refer to its sections. Read the named section before each task.
- This slice adds `run_as` to the command runner, the worker user (named by `REVIEW_AGENT_WORKER_USER`, refused when half set up), the worktree handed to it, its environment, the ending of its processes, a startup check that it cannot reach the sign-ins, a four-stage `Dockerfile` with a test stage, container tests, and `docs/container.md`. Nothing changes for a plain machine (D3).
- Base from earlier slices: `CommandRunner`/`SubprocessCommandRunner` (`process/`), `build_isolated_env`, `Workspace`, `Worktree`, `end_run`, `run_git`, `remove_tree`, `WorkspacePaths`/`lock_path` (`workspace/`), `cli._workspace`, and the tests' `RecordingRunner`, `ReplayingCommandRunner`/`RecordedCall`, `local_workspace` (`tests/support/workspace_setup.py`).
- Prerequisites: Docker (Docker Desktop on the development Mac). No new Python package. Live `gh` reads on github.com, model spend, docker builds and runs, and writes on the scratch repository (`{operator}/review-agent-scratch`, see `DEVLOG.md`) are pre-authorized. `{operator}` is the output of `gh api user --jq .login`; stop if it is empty. Nothing writes to any other repository.
- **The one step that needs the Project Manager:** signing Claude Code in as the worker user is an interactive `/login` (design, Interfaces Required, "Not checked"). Task 21 says where; the steps that do not need it run first.
- Work on the slice branch `105-slice.one-person-per-instance-in-a-container` (Task 1). Read the target with `cf config get git.integration_branch`; empty means `main`. Commit only at the `**Commit**:` markers, from the repository root.
- Tool guides: for the `Dockerfile` and `docker run`, read `ai-project-guide/tool-guides/docker/01-image-and-build.md` (exact-version and digest pins, checksum-verified downloads) and `02-entrypoint-and-process-model.md` (`--init`, stop timeouts). No tool guide covers Python, Pydantic, Typer, `gh` or `uv`; the existing code is the reference, and `uv`'s own documentation (use context7 if needed).
- Rules that apply to every task:
  - `project-documents/ai-project-guide/project-guides/rules/python.md`. Source files near 300 lines, functions near 50. Each package's `__init__.py` exports its names, except the two `worker_user` modules Task 13 names. Every public module, class and function has a docstring.
  - Every handler this slice adds logs with `logger.exception` before raising a named error `from` the caught one, except these four, which do not re-raise: `find_os_user`'s `KeyError` (an unknown name is None), the probe's per-path `OSError` (that path is false on all three), `end_run`'s carried end-of-run failure (D6), and the kill child's `ProcessLookupError` (no process to end). Each has a comment saying why. Existing handlers are not changed.
  - Values used in comparisons or printed as fixed words are defined once and imported (the variable's name, the child modules' names, the shared child timeout, the probe's fields). No silent fallback values.
  - After each task run `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` ("the four checks"). All must pass before the task is checked off.
  - **Existing tests.** Mechanical updates (a changed signature such as `CommandRunner.run`, `Workspace`, `Worktree`, `build_isolated_env` or `end_run`; a moved name; a pinned set, count or text) are made in the task that makes the change, in every test and support file it breaks, including every override of `run` (`PushTimesOut` in `tests/test_commit_push.py`, `PushThenTimeout` in `tests/support/round_helpers.py`, `FailingWorktreeAdd` in `tests/test_workspace_worktree.py`). A test changes what it asserts only where a named design decision reverses the behavior it pins; note each such test under the task, with the decision. Tests named below are examples, not the whole list.
  - **No test on a plain machine switches user or runs the kill child for real.** The kill child signals every process its user may signal; run as the developer it would end the developer's session. Outside `tests/container/`, calls with `run_as` go through the replaying runner or `RecordingRunner`'s `as_user` answer (Task 2), never `SubprocessCommandRunner`.
  - No test sleeps or reaches the network. Tests that need git use real `git` under `tmp_path`.
- Next slice: 106, CI and the README; it builds this slice's image and runs its `test` stage.

## Tasks

### Task 1: Slice branch
**Effort**: 1/5

- [x] **Create the slice branch** `105-slice.one-person-per-instance-in-a-container` from the target, or switch to it if it exists.
- [x] **Success criteria**:
  - [x] `git branch --show-current` prints the branch name, and the four checks pass on it before any change.

### Task 2: OsUser and run_as in the runner
**Effort**: 2/5
**Objective**: D2, and `OsUser`/`find_os_user` of D3. `Worktree.run` does not pass `run_as` yet (Task 9).

- [x] **`process/os_user.py`**: `OsUser` (frozen dataclass: `name`, `uid`, `gid`, `home: Path`, API Contracts) and `find_os_user(name) -> OsUser | None`: `pwd.getpwnam`, the entry's `pw_uid`, `pw_gid`, `pw_dir`; the `KeyError` of an unknown name gives None (comment: an unknown name is an answer, D3).
- [x] **`popen_user_arguments(user: OsUser | None)`** in `process/subprocess_runner.py`, public and pure: none gives no arguments; a user gives `user=uid`, `group=gid`, `extra_groups=[]`. Typed (for example a `TypedDict`) so pyright checks the `Popen` call.
- [x] **`CommandRunner.run`** gains `run_as: OsUser | None = None`, documented. **`SubprocessCommandRunner.run`** passes it to `_start`, which adds `popen_user_arguments(run_as)` to `Popen`. A refused start stays the `CommandStartError` it is today. The group kill, timeout and stdin are unchanged.
- [x] **Exports**: `process/__init__.py` exports `OsUser`, `find_os_user` and `popen_user_arguments`.
- [x] **Test runners** (`tests/support/`):
  - [x] `RecordedCall` gains `run_as: OsUser | None = None` as its last field; `ReplayingCommandRunner.run` and `RecordingRunner.run` take `run_as` and record it.
  - [x] `RecordingRunner` gains `as_user: Callable[[RecordedCall], CommandResult] | None = None`. A call with a `run_as` is never passed to `inner`: it is answered by `as_user`, or raises `AssertionError` naming the user when `as_user` is None. Calls without `run_as` run as today.
  - [x] Every override of `run` (the three named in the rules) takes `run_as` and passes it on.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 3: Tests for OsUser and run_as
**Effort**: 1/5

- [x] **`tests/test_os_user.py`** (new): `find_os_user` of the current user's name (`pwd.getpwuid(os.getuid()).pw_name`) gives that entry's uid, gid and home; a name the system does not have gives None (Test Cases).
- [x] **`popen_user_arguments`**: None gives none; a user gives exactly the three arguments with `extra_groups` empty.
- [x] **Test runners**: the replaying runner records `run_as`; `RecordingRunner` answers a `run_as` call through `as_user` without running it, and raises `AssertionError` with no `as_user`.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: run a command as another OS user`

### Task 4: IsolationError and resolve_worker_user
**Effort**: 2/5
**Objective**: D3's table.

- [x] **`errors.py`**: `IsolationError(ReviewAgentError)`, docstring: the worker user is missing, refused, or can reach what it must not.
- [x] **`worker_user/constants.py`**: `WORKER_USER_VARIABLE = "REVIEW_AGENT_WORKER_USER"` and `ROOT_UID = 0`.
- [x] **`worker_user/resolve.py`**: `resolve_worker_user(parent_env, effective_uid, find_user) -> OsUser | None`, applying D3's six rows in order; an empty value counts as not set. Each refusal says what to do: running as root needs the variable; review-agent is not root and cannot switch user; the value names no user (the value in the message); the user's uid is 0.
- [x] **`worker_user/__init__.py`** exports `resolve_worker_user` and `WORKER_USER_VARIABLE`. Add `review_agent.worker_user` to `tests/test_imports.py`'s `MODULES`. The package imports nothing from `workspace`, so `workspace` can import it (Tasks 11, 13).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 5: Tests for resolve_worker_user
**Effort**: 1/5

- [x] **`tests/test_resolve_worker_user.py`** (new), with a stub `find_user` that records its argument: one test per D3 row, and the Test Cases lines: not root, unset and empty (None, `find_user` not called); root, unset and empty (`IsolationError` naming `REVIEW_AGENT_WORKER_USER`); not root, set (`IsolationError`); root, unknown name (`IsolationError` naming the value); root, a name whose uid is 0 (`IsolationError`); root, another user (that `OsUser`).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: resolve the worker user from the environment`

### Task 6: The worker user's environment
**Effort**: 2/5
**Objective**: D4's environment; D7's "the two `isolation/` paths become functions of the state directory".

- [x] **`workspace/workspace_paths.py`**: `isolated_gh_dir(state_dir)` (`{state}/isolation/gh`) and `isolated_git_config(state_dir)` (`{state}/isolation/gitconfig`), as `lock_path` is. `WorkspacePaths.gh_config_dir` returns `isolated_gh_dir(self.state_dir)`, so its callers do not change.
- [x] **`build_isolated_env(parent_env, gh_config_dir, git_global_config, worker_user)`** (API Contracts). Without a worker user the result is exactly today's and `git_global_config` is not used. With one: `HOME` is the user's home and `USER` its name; `GIT_CONFIG_GLOBAL` is `git_global_config`; `GIT_CONFIG_COUNT` is 3, adding `core.excludesFile` and `core.attributesFile` set to `os.devnull`. Each git key name is a module constant.
- [x] **Callers**: `Workspace.open_worktree` passes `isolated_git_config(state_dir)` and None (Task 9 passes the user). Tests and support files that call it change mechanically (`tests/test_isolated_env.py`, `tests/test_process_worker.py`, `tests/test_worktree.py`, `tests/support/round_setup.py`, `tests/support/git_repos.py` among them).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 7: Tests for the worker user's environment
**Effort**: 1/5

- [x] **`tests/test_isolated_env.py`**: the existing tests pass with no worker user, keys unchanged (Technical Requirements). With a worker user: `HOME`, `USER`, `GIT_CONFIG_GLOBAL`, the three `GIT_CONFIG_KEY_n`/`VALUE_n` pairs; the parent's `HOME`, `GH_TOKEN` and `GITHUB_TOKEN` absent. A real `git config --get core.excludesFile` with that environment (the configuration file written under `tmp_path`) prints the null device.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: build the worker user's isolated environment`

### Task 8: give_tree
**Effort**: 2/5
**Objective**: D5's owner change.

- [x] **`workspace/give_tree.py`**: `give_tree(root, user)`: changes the owner and group of `root` and of every entry under it to the user's uid and gid with `os.chown(..., follow_symlinks=False)`. Walk without following links (`os.walk(root, followlinks=False)` lists a link to a directory but does not descend). `os.walk` ignores errors unless given `onerror`: pass one that raises. Any `OSError` (a vanished root included) is logged and raised as a `WorkspaceError` naming the path.
- [x] **Tests** in `tests/test_give_tree.py` (new), on a plain machine with the current user as `user` and `os.chown` recorded through `monkeypatch`: every directory, file and link in the tree (the root included) is passed once with `follow_symlinks=False`; a link to a file outside and a link to a directory outside: nothing outside the tree is passed and the directory's contents are not visited; a root that is a link to a directory: only the link is passed and nothing under its target; a root that does not exist gives `WorkspaceError` naming it (Test Cases). Then one run with the real `os.chown` to the current user's own ids succeeds.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: hand a tree to another user without following links`

### Task 9: Workspace and Worktree hold the worker user
**Effort**: 3/5
**Objective**: D2's `Worktree.run`, D4's `isolation/gitconfig`, D5, and Data Flow "In a run" steps 2 to 5. The ending of processes is Task 11.

- [x] **`Worktree.__init__`** gains keyword `run_as: OsUser | None`; `run` passes it to the runner. No git method passes it (`run_git` never does). Callers change mechanically (`tests/test_process_worker.py`, `tests/test_worktree.py`, `tests/support/round_setup.py`).
- [x] **`Workspace.__init__`** gains `worker_user: OsUser | None` (API Contracts), held for the runs. Callers change mechanically: `cli._workspace` passes None (Task 15 changes respond and watch), `tests/support/workspace_setup.py`'s `local_workspace` gains a `worker_user: OsUser | None = None` parameter, and the direct constructions in `tests/test_workspace_lock.py`, `tests/test_run_round.py` and `tests/test_round_helpers.py` pass None.
- [x] **One private method** builds the isolated environment from the state directory and the worker user (`isolated_gh_dir`, `isolated_git_config`); `open_worktree` uses it, and Task 13's `check_isolation` will.
- [x] **`workspace/safe_directory.py`**: `write_safe_directory(runner, config_file, worktree, env, cwd)`: `remove_file(config_file)`, then `run_git` of `config --file {config_file} safe.directory {worktree}` with `NO_REPOSITORY`, so git does the quoting (D4).
- [x] **`_prepare`**, with a worker user, after `read_admin_dir`: `write_safe_directory`, then `give_tree(worktree, user)`; then the `Worktree` with `run_as=user`. Without one, neither runs and `run_as` is None. Both are inside `open_worktree`'s `try`, so a failure removes the worktree through `end_run` as any `_prepare` failure does.
- [x] `workspace.py` stays near 300 lines.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 10: Tests for the workspace's worker user
**Effort**: 2/5

- [x] **`tests/test_workspace_worker_user.py`** (new), with `local_workspace(tmp_path, RecordingRunner(...), worker_user=...)` where the user is the current user (`find_os_user` of its name), so `give_tree` works without root:
  - [x] Every recorded git call of `open_worktree` and of `tree_id`, `changed`, `read_change` and `clone_snapshot` inside the block has `run_as` None (Technical Requirements).
  - [x] `isolation/gitconfig` holds one `safe.directory`, the worktree (read back with `git config --file … --get-all safe.directory`); `worktree.env["GIT_CONFIG_GLOBAL"]` names it.
  - [x] A file left by an earlier run naming another worktree: after the next open it names only the new worktree (Test Cases).
  - [x] A worktree path that needs quoting (a space, a quote, a backslash and a `#` in a directory above it): read back exactly.
  - [x] `give_tree` raising (patched) is a `WorkspaceError`, and the worktree, the index and the marker are removed.
- [x] **`Worktree.run`** with a `ReplayingCommandRunner`: the recorded call's `run_as` is the worktree's user; with none it is None (Test Cases: not root, the variable not set).
- [x] **Without a worker user** (`local_workspace` default): `GIT_CONFIG_GLOBAL` is the null device and no `isolation/gitconfig` is written.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: hand the worktree to the worker user and run in it as that user`

### Task 11: end_worker_processes
**Effort**: 3/5
**Objective**: D6, and Data Flow "In a run" steps 1 and 6.

- [x] **`worker_user/constants.py`**: `WORKER_USER_CHILD_TIMEOUT_SECONDS` (30), shared with Task 13's probe, and the two child module names `END_PROCESSES_MODULE` and `ACCESS_PROBE_MODULE`.
- [x] **Shared stderr tail**: move `STDERR_TAIL_CHARACTERS` from `worker/process_worker.py` to `process/stderr_tail.py` with `stderr_tail(result) -> str`; `process_worker.py` uses it, and so do Tasks 11 and 13. `tests/test_process_worker.py` passes unchanged.
- [x] **`worker_user/end_processes.py`**:
  - [x] The child, under `if __name__ == "__main__"` through a `main() -> int`: when `os.geteuid()` equals `ROOT_UID` it prints a refusal to stderr and returns non-zero without signalling (as root, `kill(-1)` would end the container); otherwise `os.kill(-1, signal.SIGKILL)`, where `ProcessLookupError` (no process to end) returns 0, with a comment.
  - [x] `end_worker_processes(runner, user, env)`: runs `[sys.executable, "-I", "-m", END_PROCESSES_MODULE]` with `run_as=user`, `env`, and the shared timeout. A non-zero exit is a `WorkspaceError` with the stderr tail; `RUNNER_ERRORS` are caught, logged and raised as one `WorkspaceError`, as `run_git_result` does.
- [x] **`open_worktree`**, with a worker user: the environment is built first, then `end_worker_processes`, before the `isolation/gh` directory is emptied or anything else is made or removed (Data Flow step 1). Its error is raised; nothing was made.
- [x] **`end_run`** gains `worker_user: OsUser | None`. With one, its first step is `end_worker_processes`; a `WorkspaceError` is logged and carried in the returned list, and the snapshot, the removals and the marker still run (D6). `Workspace._end` passes it. The fake `failing_end_run` in `tests/test_run_round_hand_off.py` changes mechanically.
- [x] **Task 10's tests** now make the kill call through their `RecordingRunner`, which raises `AssertionError` for a `run_as` call with no `as_user` (Task 2). Give each of them `as_user` answering exit 0 (`tests/test_workspace_worker_user.py`).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 12: Tests for end_worker_processes
**Effort**: 2/5

- [x] **`tests/test_end_worker_processes.py`** (new), with the replaying runner: the exact argv, `run_as` and timeout; the environment is the isolated one, so a parent `GH_TOKEN` is absent (Test Cases); a zero exit returns; a non-zero exit is a `WorkspaceError` holding the end of stderr; each of the four runner errors is a `WorkspaceError`.
- [x] **The child's `main`**, called in-process with `os.kill` and `os.geteuid` patched (never run for real here): it sends `SIGKILL` to `-1`; `ProcessLookupError` returns 0 (Test Cases: no process of the worker user); uid 0 returns non-zero and sends nothing.
- [x] **In a run**, with `local_workspace(..., worker_user=current user)` and `RecordingRunner(as_user=…)` answering exit 0:
  - [x] The kill call is the first recorded call, and another follows the block, before the worktree is removed (assert from `as_user` that the worktree still exists).
  - [x] The start's kill exiting non-zero: `WorkspaceError`; no git call, no marker.
  - [x] The end's kill exiting non-zero or timing out: the worktree and the index are removed, the marker stays, and the error is raised after the block (Test Cases).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: end the worker user's processes at the start and end of a run`

### Task 13: The startup check
**Effort**: 3/5
**Objective**: D7.

- [x] **`worker_user/access_probe.py`**: the Pydantic models `ProbeRequest` (`paths: list[str]`) and `ProbeAnswer` (`paths: list[PathAccess]`, each `path`, `readable`, `writable`, `enterable`), and the child under `if __name__ == "__main__"`: it reads a `ProbeRequest` from stdin and prints a `ProbeAnswer`. For each path: `readable` is a file that opens for reading or a directory that lists; `writable` is `os.access(path, os.W_OK)`; `enterable` is a directory with `os.access(path, os.X_OK)`. A path that does not exist or cannot be examined is false on all three.
- [x] **`worker_user/check_isolation.py`**: `check_worker_isolation(runner, user, env, hidden, shared)` (API Contracts): runs the probe as `[sys.executable, "-I", "-m", ACCESS_PROBE_MODULE]` with `run_as=user`, `env`, the shared timeout and the request on stdin. A hidden path with any access, or a shared path not enterable or writable, is an `IsolationError` naming the path and what the worker user can do with it. A non-zero exit, or an answer that is not a `ProbeAnswer` or does not answer exactly the paths asked, is an `IsolationError` with the stderr tail; `RUNNER_ERRORS` are caught, logged and raised as one `IsolationError`.
- [x] **`Workspace.check_isolation(hidden)`**: without a worker user it returns at once (docstring: nothing to check). With one: `make_directory(state_dir)`, the environment from Task 9's private method, then `check_worker_isolation(..., hidden, shared=[state_dir])`.
- [x] **Exports**: `worker_user/__init__.py` does not export `check_worker_isolation` or `end_worker_processes`. Importing them there would import the child modules, and `python -m review_agent.worker_user.{child}` would then print a `RuntimeWarning` to the child's stderr. `workspace` imports them from their modules.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 14: Tests for the startup check
**Effort**: 2/5

- [x] **`tests/test_check_worker_isolation.py`** (new), with scripted probe answers through the replaying runner; the Test Cases lines: the configuration file readable (`IsolationError` naming it); the parent's home enterable and nothing else (`IsolationError`); a `GH_CONFIG_DIR` directory readable (`IsolationError` naming it); the state directory not enterable, and writable (each an `IsolationError`); all clear (returns); a non-zero exit and an answer that is not the model (each an `IsolationError` with the end of stderr); a start error and a timeout (each an `IsolationError`); the request on stdin lists the hidden and shared paths; a parent `GH_TOKEN` is absent from the probe's environment.
- [x] **The probe child, for real as the current user** (no `run_as`: `subprocess.run` of the module under `tmp_path`): a readable file, a missing path, a directory (readable, writable, enterable); a file of mode 000 (not readable; skip as root, with the reason).
- [x] **`Workspace.check_isolation`**: with no worker user, no call and no state directory made; with one, the state directory exists before the probe runs, and the shared list is exactly it.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: check at startup that the worker user cannot reach the sign-ins`

### Task 15: The command line
**Effort**: 2/5
**Objective**: D3's command-line paragraphs; Data Flow "At the start of `respond` and `watch`".

- [x] **`cli.py`**: `_round_workspace(runner) -> Workspace`, the one function `respond` and `watch` use in place of `_workspace`: `resolve_worker_user(os.environ, os.geteuid(), find_os_user)`, the `Workspace` with that user, then `check_isolation(hidden)` where `hidden` is the workspace's `home`, `config_path()`, and `Path(os.environ["GH_CONFIG_DIR"])` when that is set and not empty. It runs before the configuration is loaded and before any host call. `findings`, `report` and `end` are unchanged (`end` keeps `_workspace`, no worker user).
- [x] **`tests/conftest.py`**: an autouse fixture replaces `review_agent.cli._round_workspace` with one that returns `cli._workspace(runner)` (no worker user), so the suite passes as root, unless the test has the marker `real_worker_user` (registered in `pytest_configure`).
- [x] `cli.py` stays near 300 lines.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 16: Tests for the command line
**Effort**: 2/5

- [x] **`tests/test_cli_worker_user.py`** (new), marked `real_worker_user`, through Typer with `failing_runner()` and `os.geteuid` patched to 0; the Test Cases lines: `respond {url}` and `watch --once` with the variable unset, and empty: exit 1, one `error:` line naming `REVIEW_AGENT_WORKER_USER`, no runner call, and no configuration error although no configuration file exists (the refusal comes first); not root with the variable set: exit 1.
- [x] **Not root with the variable unset** (`os.geteuid` patched to a non-zero uid, the plain machine's path): `respond {url}` and `watch --once` get past the workspace to the missing-configuration `error:` line, with no `IsolationError` and no runner call (no probe).
  Note: `respond` is run with `--dry-run` there, because a real `respond` reads the commit identity (one git call) before it loads the configuration; the dry run skips that read, so it shows no probe call.
- [x] **`findings`, `report` and `end` as root with the variable unset** (Test Cases): each runs as its existing CLI test does (reuse that test's replayed calls with `os.geteuid` patched), with no `IsolationError`.
- [x] **With a worker user** (`find_os_user` patched to return a stub, root patched): `respond` calls `check_isolation` with the home, the configuration path, and `GH_CONFIG_DIR` and `XDG_CONFIG_HOME/gh`, each only when set (patch `Workspace.check_isolation` to record the call and raise an exception of the test's own, which the test expects, so `respond` stops there).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: resolve and check the worker user in respond and watch`

### Task 17: The image
**Effort**: 3/5
**Objective**: D9, and D11's `test` stage.

- [x] **`.dockerignore`**: excludes everything, then allows `pyproject.toml`, `uv.lock`, `src/` and `tests/`, then excludes again `**/__pycache__`, `**/.env*` and `**/.context-forge.local.toml`, so nothing else of a checkout reaches a layer (D9).
- [x] **`Dockerfile`**, four stages in this order: `build`, `base`, `test`, `runtime` (last, so a build with no `--target` makes the instance's image).
  - [x] **Pins, read from the publishers while writing**: the Python base image by a 3.12 slim Debian version tag and its digest (`docker buildx imagetools inspect`), the same for `build` and `base`; `uv` by the version tag and digest of its image (`ghcr.io/astral-sh/uv`), the version `uv --version` prints locally; `gh` by `ARG GH_VERSION`, set to the bare version on the first line of `tests/fixtures/gh-version.txt` (the file holds the whole `gh --version` banner), with the `sha256` of `gh_{version}_linux_amd64.tar.gz` and `_arm64.tar.gz` from the release's `checksums.txt`, chosen by `TARGETARCH`; any other architecture fails the build.
  - [x] **`build`**: `uv sync --frozen --no-dev --no-editable` into `/opt/review-agent/.venv`; downloads `gh` and verifies it with `sha256sum -c` before extracting.
  - [x] **`base`**: the environment and the `gh` binary copied in; `git` and `ca-certificates` from the Debian archive (`--no-install-recommends`, not version-pinned, D9); `uv`; the user `worker` with uid and gid 10001 (one `ARG`) and its home `/home/worker` created and owned by it (`useradd --create-home`), so a new named volume there takes that owner; `PATH` with the environment's `bin` first, `XDG_STATE_HOME=/var/lib`, `REVIEW_AGENT_WORKER_USER=worker`, `PYTHONUNBUFFERED=1`; `ENTRYPOINT ["review-agent"]`, `CMD ["watch"]`. No `USER` line, no `VOLUME`.
  - [x] **`test`**: from `base`, adds the development dependencies into the same `/opt/review-agent/.venv` (`UV_PROJECT_ENVIRONMENT=/opt/review-agent/.venv`, `uv sync --frozen --no-editable`), so `pytest` is on `PATH`, and the tests in a working directory holding `pyproject.toml` (its `pythonpath` finds `tests`); `ENTRYPOINT ["pytest"]`, `CMD ["tests/container"]`.
  - [x] **`runtime`**: `FROM base`, nothing added.
- [x] **`tests/test_dockerfile_pins.py`** (new): the Dockerfile's `GH_VERSION` equals the version on the fixture's first line, so the two cannot drift. Skipped, with the reason, where the Dockerfile is absent (the test image, which `.dockerignore` keeps it out of).
- [x] **Checks** (run each; record the output's key line under this task):
  - [x] `docker build -t review-agent .` and `docker build --target test -t review-agent-test .` succeed.
    Result: both builds exited 0 (Python base `python:3.12.16-slim-trixie@sha256:5b5fe805...`, uv 0.13.5, gh 2.102.0).
  - [x] `docker run --rm review-agent --help` lists the commands; `docker run --rm review-agent nonsense` exits non-zero.
    Result: `review-agent --help` lists findings, respond, end, report and watch; `review-agent nonsense` exits 2 ("No such command 'nonsense'").
  - [x] `docker run --rm --entrypoint sh review-agent -c 'id worker; ls -ld /home/worker; ls -a /opt/review-agent; git --version; gh --version; uv --version'` shows uid 10001, `/home/worker` owned by `worker`, no checkout files beyond the environment, and git at or above `MINIMUM_GIT_VERSION`.
    Result: `uid=10001(worker) gid=10001(worker)`; `drwx------ worker worker /home/worker`; `/opt/review-agent` holds only `.venv`; `git version 2.47.3`, `gh version 2.102.0`, `uv 0.13.5`.
  - [x] Walkthrough step 3's two refusals print their `error:` lines and `exit 1`.
    Result: root with empty variable: `error: running as root needs REVIEW_AGENT_WORKER_USER: ...` then `exit 1`; `--user worker`: `error: REVIEW_AGENT_WORKER_USER is set to 'worker', but review-agent is not root and cannot switch user: ...` then `exit 1`.
  - [x] In the test stage's working directory, `docker run --rm --entrypoint sh review-agent-test -c "find . -name __pycache__ -o -name '.env*' -o -name .context-forge.local.toml"` lists nothing, although the checkout's `tests/` holds `__pycache__`.
    Result: in /opt/review-agent-tests the find printed nothing (only `done`), although the checkout's `tests/` holds `__pycache__`.
- [x] **Success criteria**:
  - [x] The four checks pass, and every check above gave its result.

**Commit**: `feat: add the container image`

### Task 18: Container test infrastructure
**Effort**: 2/5
**Objective**: D11's `tests/container/conftest.py` and the helpers its tests share.

- [x] **`tests/container/conftest.py`**: an autouse fixture skips each test, with the reason, unless `os.geteuid()` is 0 and `find_os_user` of `REVIEW_AGENT_WORKER_USER` returns a user. A fixture gives that `OsUser`.
- [x] **A state-directory fixture** under a directory the worker user can enter: pytest's `tmp_path` is under a root-only directory (mode 700), where the worker could not enter its worktree. Make a fresh directory with `tempfile.mkdtemp(dir="/var/tmp")`, then `chmod` it to 755 (`mkdtemp` makes it 700), removed after the test.
- [x] **`tests/container/support.py`**: `local_workspace` set up in that directory with the real worker user and `SubprocessCommandRunner`; `worker_processes(uid) -> list[int]`, read from `/proc/*/status`; a `RecordingRunner` whose `as_user` runs the recorded call for real, for tests that assert which calls switched user.
- [x] **Success criteria**:
  - [x] The four checks pass on the Mac, with `tests/container` reported as skipped and its reason shown (`uv run pytest -rs`).

**Commit**: `test: add the container test infrastructure`

### Task 19: Container tests
**Effort**: 3/5
**Objective**: every "In the container" line of Test Cases, and D5's and D6's hostile-tree cases with real users.

- [x] **`tests/container/test_run_as.py`**: a command through `Worktree.run` reports the worker's uid and gid, no supplementary group, and `HOME` the worker's home; every git call of review-agent's own in the run has `run_as` None.
- [x] **`tests/container/test_worker_git.py`**: the worker's `git diff` and `git status` in a handed-over worktree work, including under a path that needs quoting; its `git commit` fails and the clone snapshot is unchanged; a worker-user home holding `.config/git/ignore` naming a new file and `.config/git/attributes`: `tree_id` includes that file with the bytes the worker wrote.
- [x] **`tests/container/test_give_tree.py`**: a link to a file of root's: the link belongs to the worker, the file to root with its mode unchanged; a link to a directory outside: nothing outside changes owner; a worktree a killed run left half handed over is removed by the next run's open.
- [x] **`tests/container/test_worker_leftovers.py`**: the worker leaves directories of mode 000 and a file of mode 000: `tree_id` includes the file and the worktree is removed at the end with no `restoring the owner's permissions` warning (`caplog`); a command leaves a `setsid` process: it is gone after the run, while the test process lives; `KeyboardInterrupt` raised in the block while a worker process runs: the worker's processes are gone, the worktree and the marker removed, the interrupt raised again; a command past its timeout inside `open_worktree`: `CommandTimedOutError`, and no worker process remains after the block.
- [x] **`tests/container/test_isolation_probe.py`**: the real probe as the worker: `/root`, a file under it, and a directory of mode 700 owned by root elsewhere give no access, so `check_worker_isolation` passes; a directory of mode 755 owned by root, as a hidden path, fails naming it; the state directory fixture passes as shared, and one under `/root` fails.
- [x] **Run**: rebuild the test image and run `docker run --rm --init {caps} review-agent-test` with `{caps}` as under the design's "Running an instance". Every test of `tests/container` passes and none is skipped.
    Result: 19 passed, none skipped (12 repeated runs, same). Note: `docker run ... review-agent-test -rs -q` without the directory replaces CMD and runs the whole suite.
- [x] **Success criteria**:
  - [x] The four checks pass on the Mac, and the container run above passed.

Decisions: `worker_processes` leaves out zombies (dead, waiting for init to reap). The stray process is started with Python's `Popen(start_new_session=True)`, not shell `setsid ... &`: the shell version lost a race with the runner's group kill after `sh` exited.

**Commit**: `test: prove the worker user's isolation in the container`

### Task 20: The suite as root
**Effort**: 2/5
**Objective**: Technical Requirements: the suite passes as root too (D3).

- [x] **Run** `docker run --rm --init {caps} --entrypoint pytest review-agent-test tests`.
  Result: `docker run --rm --init {caps} --entrypoint pytest review-agent-test tests` gave 1026 passed, 15 skipped (all `skip_as_root` or the Dockerfile pin test, which skips in the image); the Mac gave 1022 passed, 19 skipped (the container tests).
- [x] **Fix what fails.** A test whose premise is a permission root does not get (root with `DAC_OVERRIDE` reads and removes anything) is skipped as root, with the reason, through one shared marker in `tests/support/` (examples: the unwritable state directory in `tests/test_workspace_lock.py`, and Task 14's mode-000 probe test). `tests/test_file_operations.py` and `tests/test_workspace_read_only.py` already skip as root at module level. Any other failure is diagnosed and fixed in the code or as a mechanical update; note each skipped test under this task.
  Result: one failure as root, `test_unwritable_state_directory` in `tests/test_workspace_lock.py` (root writes into a mode-500 directory); skipped as root through the new shared marker `skip_as_root` in `tests/support/root_marker.py`. The same marker now replaces the inline skips in `tests/test_file_operations.py`, `tests/test_workspace_read_only.py` and Task 14's mode-000 probe test in `tests/test_check_worker_isolation.py`. No other failure.
- [x] **Success criteria**:
  - [x] The whole suite passes as root in the test image, and the four checks pass on the Mac.

**Commit**: `test: run the whole suite as root in the test image`

### Task 21: Live walkthrough
**Effort**: 3/5
**Objective**: the design's Verification Walkthrough, steps 1 to 9, and the Integration Requirements. A step that fails because of this slice's code is a bug in this slice: fix it with a test, then run the step again. When a step fails, still run the steps that do not depend on it. `{person}` is `{operator}`; `{config}` is a new directory from `mktemp -d`; `{name}` is the scratch repository.

- [x] **Steps 1 to 3**: the four checks, both builds, the container tests, the two refusals.
  Result: four checks pass on the Mac (1022 passed, 19 skipped); both images built; `docker run --rm {caps} review-agent-test` gave 19 passed (tests/container), none skipped; the two refusals print their `error:` lines and `exit 1`.
- [x] **Step 4, host sign-in and identity**: make `{config}/review-agent/` and `{config}/git/`; copy `~/.config/review-agent/config.toml` there, reduced to the scratch section with a `[watch]` table. Sign `gh` in without a prompt from the operator's existing sign-in: `gh auth token | docker run -i --rm {mounts} --entrypoint gh review-agent auth login --hostname github.com --with-token`. Set `user.name` and `user.email` as the design shows.
  Result: `{config}` is a `mktemp -d` directory holding `review-agent/config.toml` (scratch section, `[watch] poll_seconds = 20`, no `request_review_from`), `gh/` (signed in by piping `gh auth token` into `gh auth login --with-token` in the container) and `git/config` (name and email of the host's global git configuration).
- [x] **Step 4, model sign-in**: check whether the worker volume already holds one with this one command, which runs `claude -p`, not `review-agent -p`: `docker run --rm {mounts} --user worker --entrypoint /opt/review-agent/.venv/lib/python3.12/site-packages/claude_agent_sdk/_bundled/claude review-agent -p "Reply with OK."`. If it prints OK, continue.

  If it does not, write under this item: `BLOCKED: the model sign-in needs the Project Manager's interactive /login`, followed by the design's step 4 `--user worker` command for the Project Manager to run, and run steps 5 and 9 before stopping. Continue from step 6 once the check prints OK.

  Result: the check printed `Not logged in · Please run /login`.
  Resolved: the Project Manager signed in with `/login` in that container (the claude.ai code-paste flow; the code went in through `docker attach`); the worker volume now holds `/home/worker/.claude/.credentials.json`, and the check above prints `OK`. Continue from step 6.
- [x] **Step 5**: the worker user cannot list `/root/.config` and `gh auth status` as it reports no sign-in; `findings {pr}` in the instance prints the operator and the finding; the macOS mount outside `/root` is refused, naming `/open/gh`, `exit 1`.
  Result: `ls /root/.config` as worker: `Permission denied`; `gh auth status` as worker: `You are not logged into any GitHub hosts`; `findings https://github.com/ecorkran/review-agent-scratch/pull/14` printed `Operator ecorkran on github.com` and the one finding; `/open/gh` mount: `error: worker can read and write and enter /open/gh, which holds a sign-in: mount it under /root, which only root can enter`, `exit 1`. Differences from the design to record at the end: `findings` takes the pull request URL, not its number; `{pr}` 13 has no finding, 14 has one (answered, unresolved); the refusal says "can read and write and enter", not "can read it".
- [x] **Step 6**: `respond {pr} --dry-run` in a container prints a plain machine's report, `exit 0`; `find` lists nothing; then `end {pr} --dry-run` and `report` in the instance print what they print on a plain machine (Integration Requirements).
  Result: dry run on scratch PR 18 exit 0, no error lines, `find` on worktrees empty; own review exit 2 once (FAIL verdict, by design) and 0 in the instance's round; `end --dry-run` said `error: round 1 waits for a review` (exit 1); `report` printed the measure, `findings` printed `round 1 finished`.
- [x] **Step 7**: start the instance with the documented command; the log shows `watching`, a `run:` line and a full round; the thread is answered and resolved; `docker top` during the worker shows the worker child under uid 10001 and only init and `review-agent` after. During that round, a `respond {pr}` in a second container on the same state volume fails on the run lock (Integration Requirements).
  Result: instance logged `watching`, `run:` for PR 18, a full round (pushed bcb08fe, thread resolved); `docker top` showed claude and sq under uid 10001 during the worker, init and review-agent only after; second container's respond failed on the run lock (`a run is in progress: another review-agent holds /var/lib/review-agent/lock`, exit 1).
- [x] **Step 8**: the leftover `setup` on `{pr2}`, with no warning on stderr and `find` empty; `setup` put back; `{pr2}` closed.
  Result: setup leaving a setsid sleep and a read-only __pycache__ tree: exit 0, no warning, `find` empty; setup restored; PR 19 closed.
- [x] **Step 9**: `docker stop` prints `130 false` and `docker ps` does not list the instance.
  Result: the instance started with the documented command logged `watching github.com: github.com/ecorkran/review-agent-scratch`, then `no round: the pull request ended: ready` (13) and `...handed_to_person` (14); `docker stop` returned at once and `docker inspect` printed `130 false`; `docker ps` does not list it. (Run before the model sign-in, as the task says; it ran no round.)
- [x] **The design's walkthrough** is corrected to match what was run (it is a draft, including step 4's token sign-in), and **`DEVLOG.md`** records the pull requests, each step's result, and every fact that differed from the design (where Claude Code keeps its session in the worker's home included).
  Result: design corrected on 7 points listed in DEVLOG.md; DEVLOG.md entry `## 20261202 / Slice 105` added.
- [x] **Success criteria**:
  - [x] Steps 1 to 9 gave the expected results, and the four checks pass.
    Result: steps 1 to 9 gave their expected results (Step 4 model sign-in resolved by `/login`); the four checks pass.

If a step leaves the instance running (a killed shell), stop it with `docker stop review-agent-{person}` before Task 22. The container, `{config}` and the two volumes stay for Task 22, which removes them.

Code fixes a step forces, with their tests, are committed first at their own marker, before the docs commit; skip it when there are none.

**Commit**: `fix: {what the walkthrough found}`

**Commit**: `docs: record the slice 105 walkthrough`

### Task 22: docs/container.md
**Effort**: 2/5
**Objective**: D12. Written from what Task 21 ran.

- [x] **`docs/container.md`**, for a person with Docker and a working `config.toml`: the statement that this is not the shared service; building the image; the three mounts (D8); signing in to each host, setting the commit identity and signing in to the model, each one `docker run`; starting, stopping, reading the log and updating (rebuild, remove, start again); running `respond`, `findings`, `end` and `report` in the instance; adding a toolchain with an image `FROM` this one (a short example adding one Debian package); what the worker user can and cannot reach; one instance per person, named for the person, with its own three mounts.
  Result: written at docs/container.md (10 sections covering every listed topic).
- [x] **Every command in it is run** with Task 21's `{config}` and volumes, the update and the `FROM` example included; correct the text where output differs.
  Result: every command run with Task 21's config dir and volumes via a bash script: build, gh --with-token sign-in, git identity, model check OK, documented start, logs watching, stop 130 false, update rebuild and rm, respond/findings/end/report, the /open/gh refusal and two other refusals, the FROM example (jq-1.7), and an instance started from that image. Two commands were not run as written because they need a terminal: the interactive gh auth login and the interactive claude /login (the token form and the Project Manager's /login in Task 21 stood in). The text was corrected where output differed (SEP-2352 notice; end/respond on an answered pull request).
- [x] **Clean up**: `gh auth logout --hostname github.com` in a container with `{mounts}`; `docker rm -f review-agent-{person}`; `docker volume rm` both volumes; remove `{config}` and the `FROM` example's image; close `{pr}` with `gh pr close`.
  Result: gh auth logout, container removed, both volumes removed, config dir removed, review-agent-jq image removed, scratch PR 18 closed with branch deleted (PR 19 closed in Task 21).
- [x] **Success criteria**:
  - [x] Every command in the file was run and gave the text's result; `docker ps -a` and `docker volume ls` list nothing of `{person}`.
    Result: docker ps -a and docker volume ls list nothing of ecorkran (both counts 0).

**Commit**: `docs: add running one instance per person in a container`

### Task 23: Final validation
**Effort**: 1/5
**Objective**: Confirm the checks earlier tasks made.

- [x] **Full checks**: the four checks pass with zero errors on the Mac, with `tests/container` skipped and its reason shown; the load tests (`tests/load`) pass unchanged.
  Result: `ruff check` and `ruff format --check` pass (328 files formatted); `pyright` 0 errors; `pytest` 1022 passed, 19 skipped (tests/container, reason "container tests need root: run them in the image's test stage"); `tests/load` unchanged (git diff vs main empty) and passed within the suite.
- [x] **Coverage**: each Test Cases line of the design has a test (Tasks 3 to 19), and each Technical Requirement's test exists.
  Result: each Test Cases line maps to a test in tests/test_*worker*, test_give_tree, test_end_worker_processes, test_check_worker_isolation, test_cli_worker_user, test_workspace_worker_user, test_isolated_env and tests/container; spot-checked KeyboardInterrupt, timeout, ignore/attributes, process in another session, stale gitconfig and GH_TOKEN.
- [x] **`CHANGELOG.md`**: under `[Unreleased]`, one line each for the container image with `docs/container.md`, the worker user and its startup check, and ending the worker user's processes.
  Result: three lines added under `[Unreleased]` Added (image with docs/container.md; worker user and startup check; ending the worker user's processes).
- [x] **Success criteria**:
  - [x] The four checks pass and every item above is confirmed.
    Result: confirmed as above.

**Commit**: `docs: complete slice 105 validation`
