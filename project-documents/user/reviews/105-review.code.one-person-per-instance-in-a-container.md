---
docType: review
layer: project
reviewType: code
slice: one-person-per-instance-in-a-container
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md
aiModel: haiku-line-pass
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261202
dateUpdated: 20261202
reviewedSha: 78b899a374e99b00114f72b7732a572047e68df8
reviewedBlob: f400a42d6d1b60fc267d892674053c617ebc335a
reviewedBlobCurrent: true
revision_number: 2
injected: []
filesRead:
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/repository_env.py"
  - "src/review_agent/workspace/run_git.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/worker/process_worker.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "src/review_agent/workspace/give_tree.py"
  - "src/review_agent/round/run_command.py"
  - "tests/fixtures/gh-version.txt"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/worker/child.py"
searches:
  - "list_files src/review_agent/worker_user/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files Dockerfile in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/workspace/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/fixtures/gh-version.txt in /Users/manta/source/repos/manta/agent-kit"
  - "grep Workspace\\(|_workspace\\(|_round_workspace\\(|open_worktree\\(|ProcessWorker\\(|Worktree\\( in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep build_isolated_env\\(|end_run\\(|write_safe_directory\\(|give_tree\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep open_worktree|answer_in_worktree|run_round\\(|ProcessWorker|worker\\.|def end_pull_request|workspace\\. in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep \\.run\\(|run_command|cwd= in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep readme|requires-python|build-backend|\\[tool\\.pytest|testpaths|\\[tool\\.pyright\\]|include|pythonVersion in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "list_files {uv.lock,README.md,.gitignore,.env*} in /Users/manta/source/repos/manta/agent-kit"
  - "grep stdin|TEXT_ENCODING|sys\\.stdin|encode\\(|decode\\( in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep _round_workspace|real_worker_user|_worker_user\\b|plain_round_workspace in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep read_text|read_bytes|open\\(|\\.exists\\(|is_file\\(|is_dir\\(|rglob|os\\.walk|glob\\( in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep def _check_shared|argv = \\[sys\\.executable|argv = \\[|def worker_home_git_files|shutil\\.rmtree\\(git_dir|def test_respond_checks|monkeypatch\\.setattr\\(Workspace|ROOT_UID = 0|def main\\(\\)|os\\.kill\\(ALL_PROCESSES|except ProcessLookupError|return 0$|print\\(answer|sys\\.stdin\\.read|numbered = \\{|def check_\u2026 in /Users/manta/source/repos/manta/agent-kit"
turns: 33
promptTokens: 2212801
cachedTokens: 1949358
cacheWriteTokens: 263411
completionTokens: 148343
durationSeconds: 629.4
costUsd: 0.525006
runId: run-20261202-p6-56338924
squadronVersion: 0.24.49
findings:
  - id: F001
    severity: concern
    category: security-hygiene
    summary: "The isolation probe checks each path's mode, not the directories above it"
    location: "src/review_agent/worker_user/check_isolation.py:33"
  - id: F002
    severity: note
    category: consistency-rot
    summary: "The access probe's stdin and stdout depend on the locale"
    location: "src/review_agent/worker_user/access_probe.py:82"
  - id: F003
    severity: note
    category: architectural-decay
    summary: "`-I` child argv is written out three times"
    location: "src/review_agent/worker_user/check_isolation.py:60"
  - id: F004
    severity: note
    category: dependency-config-debt
    summary: "The runtime image carries `uv`, which only the build and test stages use"
    location: "Dockerfile:58"
  - id: F005
    severity: note
    category: security-hygiene
    summary: "`kill(-1)` ends every process of the named account on the host"
    location: "src/review_agent/worker_user/end_processes.py#end_worker_processes"
  - id: F006
    severity: note
    category: other
    summary: "A loop variable is shadowed in the git-config dict comprehension"
    location: "src/review_agent/workspace/build_isolated_env.py:63"
  - id: F007
    severity: note
    category: consistency-rot
    summary: "`ROOT_UID = 0` is redefined in several test modules"
    location: "tests/support/root_marker.py:9"
  - id: F008
    severity: pass
    category: correctness
    summary: "Worker commands run as the worker, and root's git cannot be steered by worker files"
    location: "src/review_agent/workspace/worktree.py:69"
  - id: F009
    severity: note
    category: consistency-rot
    summary: "A nested comprehension rebinds `value` in build_isolated_env"
    location: "src/review_agent/workspace/build_isolated_env.py#build_isolated_env"
  - id: F010
    severity: note
    category: test-debt
    summary: "The respond isolation test wraps a call that does not raise in pytest.raises"
    location: "tests/test_cli_worker_user.py#test_respond_checks_the_home_the_configuration_and_the_gh_directories_set"
---

# Review: code — slice 105

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 10 findings | $0.4892 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 4 findings | $0.0358 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | test-debt | CONCERN | tests/container/test_worker_git.py:91 | A container-test fixture deletes a home directory it does not own |
| haiku-xhigh | test-debt | CONCERN | src/review_agent/cli.py:242 | No test covers the CLI line that passes the worker user into the round's workspace |
| haiku | architectural-decay | CONCERN | tests/support/root_marker.py | Root and worker identity constants are redefined across source and test modules |
| haiku | test-debt | CONCERN | tests/container/test_support.py\#test_the_switching_runner_really_runs_as_the_worker | A test named for the switching runner asserts an unrelated workspace property |

## Findings

### [CONCERN] The isolation probe checks each path's mode, not the directories above it

`check_worker_isolation` asks the probe about `state_dir` and each hidden path only. `examine` (`access_probe.py:43-62`) checks the entry's own mode. Renaming an entry needs write permission on its parent, not on the entry. A worker that can write the parent of `state_dir` (or of a hidden path) can move the directory away and create its own in its place. The probe would still pass, and root's later runs would read the replaced tree. Root's git reads the clone's `config` through `GIT_DIR`, so a worker-written `core.fsmonitor` would run as root.

The shipped image is not affected: `/var/lib` and `/` are root-owned and not writable by `worker`. But `XDG_STATE_HOME` is operator-set, and nothing in the probe enforces the precondition. Probe each existing ancestor of `state_dir` and of each hidden path, and refuse any the worker can write. Otherwise, state the precondition in the `check_worker_isolation` docstring and the `_check_shared` message.

Reviewer: haiku-xhigh

### [NOTE] The access probe's stdin and stdout depend on the locale

`main` reads with `sys.stdin.read()` (line 82) and writes with `print` (line 84). The worker child at `worker/child.py:164-173` reads `sys.stdin.buffer` and encodes with `TEXT_ENCODING`, and the parent encodes stdin as UTF-8 (`subprocess_runner._stdin_source`). In a non-UTF-8 locale, a non-ASCII home or state path would fail the probe. That fails closed, but the two children at the same boundary should use one convention. Use `sys.stdin.buffer.read().decode(TEXT_ENCODING)` and write `.encode(TEXT_ENCODING)`.

Reviewer: haiku-xhigh

### [NOTE] `-I` child argv is written out three times

`[sys.executable, "-I", "-m", MODULE]` appears here, in `worker/process_worker.py:24` (`child_argv`), and in `worker_user/end_processes.py:35`. The `-I` flag stops a child from importing modules from its working directory, and it is the protection these children rely on. Move it into one helper and call that helper from all three places.

Reviewer: haiku-xhigh

### [NOTE] The runtime image carries `uv`, which only the build and test stages use

The `base` stage copies `uv` and `uvx` into `/usr/local/bin`, and `runtime` inherits them. The `build` stage already has its own `uv` copy (line 25). Only `test` runs `uv sync` (line 75). Move the `COPY --from=uv` into the `test` stage to keep two tools out of the instance image.

Reviewer: haiku-xhigh

### [NOTE] `kill(-1)` ends every process of the named account on the host

`end_worker_processes` sends SIGKILL to every process the named account owns, not just this instance's. It runs at the start of every round. The only guard is the root refusal in `end_processes.main`. `resolve_worker_user` does not check that the account is dedicated. In the container, that is the intent. On a shared host, a root run with `REVIEW_AGENT_WORKER_USER=alice` would end alice's sessions at the start of each round. Document the dedicated-account requirement at `resolve_worker_user`, or refuse accounts with a login shell.

Reviewer: haiku-xhigh

### [NOTE] A loop variable is shadowed in the git-config dict comprehension

The inner `for name, value in (...)` rebinds the outer `value`. The result is correct, because the tuple is built before the rebinding, and `test_worker_user_environment` pins the pairs. It still reads like a bug. Use a plain loop that assigns `GIT_CONFIG_KEY_{index}` and `GIT_CONFIG_VALUE_{index}`.

Reviewer: haiku-xhigh

### [NOTE] `ROOT_UID = 0` is redefined in several test modules

The value is also defined at `tests/container/conftest.py:19` and `tests/test_cli_worker_user.py:30`, and as `ROOT = 0` in `tests/test_resolve_worker_user.py`. `review_agent.worker_user.constants.ROOT_UID` already exists and production code uses it. Import it instead.

Reviewer: haiku-xhigh

### [PASS] Worker commands run as the worker, and root's git cannot be steered by worker files

I traced the paths that reach a worktree:
- The only `run_as` pass-through is `Worktree.run`. Its callers are the round commands (`round/run_command.py:42`) and the worker child (`worker/process_worker.py:40`).
- `_git` (`worktree.py:168-181`) sets `GIT_DIR`, `GIT_COMMON_DIR`, `GIT_WORK_TREE`, and `GIT_INDEX_FILE` (`repository_env.py:30-39`), so root's git never reads the worker-owned `.git` file.
- Root's Python reads a worktree file only in `read_admin_dir` (`workspace.py:235`), which runs before `give_tree` (`workspace.py:261`).
- `remove_tree` uses `shutil.rmtree`, which does not follow links, and its retry walk skips symlinked directories (`file_operations.py:42-69`).
- `give_tree` uses `followlinks=False` and `lchown`.
- The `end` command takes only the run lock (`end/end_pull_request.py`) and opens no worktree.

Reviewer: haiku-xhigh

### [NOTE] A nested comprehension rebinds `value` in build_isolated_env

The `numbered` dict comprehension uses `value` as the loop variable in the outer `for index, (key, value)` clause and again in the inner `for name, value in (...)` clause. The inner iterable still reads the outer `value` before it is rebound, so the output is correct. The shadowing is easy to misread and could break on a later edit. Rename one of the two variables.

Reviewer: haiku

### [NOTE] The respond isolation test wraps a call that does not raise in pytest.raises

`CliRunner.invoke` catches the `StopHere` exception and stores it on the result, so the `with pytest.raises(StopHere)` block never sees it directly. The test then re-raises `outcome.exception` inside the block to satisfy the assertion. The logic works, because a missing exception fails on the `is not None` assert. The structure is still hard to follow. Move `invoke` outside the `raises` block and assert on `outcome.exception` directly.

Reviewer: haiku

### Run Digest

- Response length: 6944 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 33
- Tokens — prompt / cached / cache write / completion / reasoning: 2212801 / 1949358 / 263411 / 148343 / not computed
- Duration: 629.4 s
- Cost: $0.53
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
