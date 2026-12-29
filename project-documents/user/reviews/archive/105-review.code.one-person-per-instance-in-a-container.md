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
reviewedSha: 27c5cb393ed03f5a55fdb7720dde7def37fb4cbb
reviewedBlob: 9066a1700d4a8db6729a83c4c8eb1f5f55174bae
reviewedBlobCurrent: true
revision_number: 1
injected: []
filesRead:
  - "src/review_agent/worker_user/end_processes.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/worker_user/check_isolation.py"
  - "src/review_agent/workspace/give_tree.py"
  - "Dockerfile"
  - "src/review_agent/workspace/repository_env.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/workspace/admin_dir.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "src/review_agent/worker/process_worker.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/workspace/state_dir.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "tests/fixtures/gh-version.txt"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/workspace/run_git.py"
  - "src/review_agent/workspace/refresh_clone.py"
  - "pyproject.toml"
  - "src/review_agent/host/gh_calls.py"
  - "tests/support/root_marker.py"
  - "tests/test_workspace_worker_user.py"
  - "tests/container/test_support.py"
searches:
  - "grep def state_dir|XDG_STATE_HOME|def clone_url|def report_errors|except ReviewAgentError|IsolationError in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "list_files tests/fixtures/gh-version.txt in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/__init__.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep open_worktree\\(|\\.run\\(|cwd= in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep GH_CONFIG_DIR|XDG_CONFIG_HOME|def gh_env|GH_ENV_OVERRIDES = in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files {pyproject.toml,uv.lock,README*,LICENSE*,.dockerignore} in /Users/manta/source/repos/manta/agent-kit"
  - "grep def git_calls|class ExpectedCall|def locked_worktree|def failing_runner|class FixedDatetime|def current_user|def write_config|def recorded_calls in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep current_user\\(\\) in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def run\\(\\s*$|def run\\(self in /Users/manta/source/repos/manta/agent-kit"
turns: 37
promptTokens: 1974963
cachedTokens: 1705858
cacheWriteTokens: 269077
completionTokens: 142021
durationSeconds: 611.2
costUsd: 0.52349
runId: run-20261202-p6-56338924
squadronVersion: 0.24.49
findings:
  - id: F001
    severity: concern
    category: security-hygiene
    summary: "The isolation probe does not hide `XDG_CONFIG_HOME/gh`"
    location: "src/review_agent/cli.py:240"
  - id: F002
    severity: concern
    category: security-hygiene
    summary: "`Workspace` runs the worker as the current user when given no worker user"
    location: "src/review_agent/workspace/workspace.py:151"
  - id: F003
    severity: concern
    category: correctness
    summary: "`give_tree` follows a symbolic link at its root"
    location: "src/review_agent/workspace/give_tree.py:25-31"
  - id: F004
    severity: concern
    category: security-hygiene
    summary: "uv image pinned by a mutable tag"
    location: "Dockerfile:10"
  - id: F005
    severity: concern
    category: consistency-rot
    summary: "The `GH_CONFIG_DIR` name is defined in cli.py but hard-coded in build_isolated_env"
    location: "src/review_agent/workspace/build_isolated_env.py#build_isolated_env"
  - id: F006
    severity: note
    category: correctness
    summary: "A single `kill(-1)` pass can miss a process forked during the pass"
    location: "src/review_agent/worker_user/end_processes.py:64"
  - id: F007
    severity: note
    category: other
    summary: "The worker now owns the worktree's `.git` file, and root's safety depends on `GIT_DIR`"
    location: "src/review_agent/workspace/workspace.py:250"
  - id: F008
    severity: note
    category: test-debt
    summary: "The last assertion of a container test does not test the runner"
    location: "tests/container/test_support.py:37"
  - id: F009
    severity: note
    category: other
    summary: "A dict comprehension in build_isolated_env rebinds `value`"
    location: "src/review_agent/workspace/build_isolated_env.py#build_isolated_env"
  - id: F010
    severity: note
    category: test-debt
    summary: "The chmod in the awkward-path test passes full st_mode, including file-type bits"
    location: "tests/container/test_worker_git.py#test_the_worker_can_diff_under_a_path_that_needs_quoting"
  - id: F011
    severity: note
    category: test-debt
    summary: "The comment on the respond isolation test contradicts the code around it"
    location: "tests/test_cli_worker_user.py#test_respond_checks_the_home_the_configuration_and_a_set_gh_directory"
  - id: F012
    severity: note
    category: consistency-rot
    summary: "ROOT_UID is redefined in several test modules"
    location: "tests/container/conftest.py"
---

# Review: code — slice 105

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 9 findings | $0.4908 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 7 findings | $0.0327 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | test-debt | CONCERN | tests/test_workspace_worker_user.py:162 | `current_user()` runs at collection time, and four modules define it |
| haiku-xhigh | architectural-decay | CONCERN | tests/support/root_marker.py:9 | One value is defined in several places, and one name has two definitions |
| haiku | test-debt | CONCERN | tests/container/test_support.py\#test_the_switching_runner_really_runs_as_the_worker | A test named for the switching runner asserts an unrelated workspace construction |
| haiku | dependency-config-debt | CONCERN | tests/test_dockerfile_pins.py:10 | The test reads a fixture file that the diff does not add |

## Findings

### [CONCERN] The isolation probe does not hide `XDG_CONFIG_HOME/gh`

`_round_workspace` hides `HOME`, the config file, and `GH_CONFIG_DIR`. The host's `gh` calls get the whole parent environment (`gh_env()`, src/review_agent/host/gh_calls.py:42-44). Their sign-in is found through `GH_CONFIG_DIR`, then `$XDG_CONFIG_HOME/gh`, then `~/.config/gh`. I'm relying on gh's documented lookup order; I did not check it here. If an operator sets `XDG_CONFIG_HOME` to a directory outside `HOME`, that sign-in is not in the hidden set, so the probe passes while the worker can read it. The shipped image does not set `XDG_CONFIG_HOME`, so this needs an operator setting. The gate is meant to prove the property, though. Add `XDG_CONFIG_HOME/gh` to `hidden` when the variable is set, and add a test beside the `GH_CONFIG_DIR` case in tests/test_cli_worker_user.py.

Reviewer: haiku-xhigh

### [CONCERN] `Workspace` runs the worker as the current user when given no worker user

`worker_user=None` means "no isolation", and nothing in `open_worktree` checks the effective uid. The root-needs-a-worker-user rule is enforced only in `_round_workspace` (src/review_agent/cli.py:229-245). `_workspace` (cli.py:224-226) builds the same `Workspace` with `None` for `end`, `findings`, and `report`. Those commands open no worktree today: `open_worktree` is called only from src/review_agent/round/run_round.py:165 and src/review_agent/round/answer_in_worktree.py:57. So this is latent. A future command that calls `_workspace` and opens a worktree would run the agent and checks as root with no error. The project rule against silent fallbacks applies. Refuse in `open_worktree` when the euid is 0 and no worker user is set. The suite's `plain_round_workspace` fixture depends on the `None` case, so the fix needs a test seam.

Reviewer: haiku-xhigh

### [CONCERN] `give_tree` follows a symbolic link at its root

The docstring says a link "is changed itself and never followed", but that holds only for entries below `root`. `_give(root, user)` uses `follow_symlinks=False`. Then `os.walk(root, followlinks=False, ...)` calls `scandir(root)`, which follows a symlink at the top. If `root` is a link to a directory, the link is re-owned and then the target's contents are handed to the worker. The one caller passes a directory that `git worktree add` just created (src/review_agent/workspace/workspace.py:235-261). A leftover link at that path is removed first (workspace.py:217-227, file_operations.py:33-36), so this is not reachable today. Fix it with `if root.is_symlink(): raise WorkspaceError(...)` before the walk, and add a test in tests/test_give_tree.py. The current tests cover links only below the root.

Reviewer: haiku-xhigh

### [CONCERN] uv image pinned by a mutable tag

The Python base is pinned by tag and digest (line 8). The uv image is pinned by tag only, `ghcr.io/astral-sh/uv:0.13.5`. A tag can move. The uv binary runs as root in the build stage (`uv sync`, line 29) and is copied into every image (line 58). The gh binary is checked against a SHA-256 (lines 33-43), so uv is the one unchecked executable. Pin it by digest the way the Python image is pinned. I did not verify the digest.

Reviewer: haiku-xhigh

### [CONCERN] The `GH_CONFIG_DIR` name is defined in cli.py but hard-coded in build_isolated_env

`cli.py` adds `GH_CONFIG_DIR_VARIABLE = "GH_CONFIG_DIR"`, while `build_isolated_env` writes the literal `"GH_CONFIG_DIR"` in its returned dict. The project rule is one value, one source, so the two should share a constant.

Reviewer: haiku

### [NOTE] A single `kill(-1)` pass can miss a process forked during the pass

`main` sends SIGKILL to -1 once. A worker process that forks while the kernel walks the process list can survive, and `end_run` then continues as if the worker were gone. The next `open_worktree` kills again before any setup, so nothing carries over from one run to the next. Between runs, though, a survivor can be alive. Repeat the kill until ESRCH, with a bound, or document that the guarantee holds only at the moment of the call. The `except ProcessLookupError: return 0` (lines 65-67) and the final `return 0` (line 68) are the same result written twice.

Reviewer: haiku-xhigh

### [NOTE] The worker now owns the worktree's `.git` file, and root's safety depends on `GIT_DIR`

`give_tree` hands the worker the `.git` file at the worktree root. Root never reads it, because every root git call with a worktree `cwd` sets the repository overlay: `Worktree._git` through `worktree_repository_env` (src/review_agent/workspace/worktree.py:168-181) and `capture_clone_snapshot` (src/review_agent/workspace/clone_snapshot.py:67-72). I checked each such call. That invariant is what stops a worker-written `.git` from redirecting root's git, and nothing at the hand-over says so. Add a sentence to `_hand_over` that names it, so a later root git call without the overlay gets caught in review.

Reviewer: haiku-xhigh

### [NOTE] The last assertion of a container test does not test the runner

`test_the_switching_runner_really_runs_as_the_worker` ends with `assert container_workspace(...).workspace is not None`. That is always true and unrelated to the runner. Remove it, or move it to a test named for `container_workspace`.

Reviewer: haiku-xhigh

### [NOTE] A dict comprehension in build_isolated_env rebinds `value`

The `numbered` comprehension uses `value` for both the outer `enumerate` unpacking and the inner loop variable. The result is correct, because the inner iterable is evaluated before the inner name is rebound. It is still easy to misread during maintenance. Renaming one of them would make it clear.

Reviewer: haiku

### [NOTE] The chmod in the awkward-path test passes full st_mode, including file-type bits

`awkward.chmod(state_parent.stat().st_mode)` passes the whole `st_mode`, not `st_mode & 0o7777`. The kernel masks the extra bits, so the call behaves as intended, but the intent is unclear. Using `0o755` as the other container tests do would be clearer.

Reviewer: haiku

### [NOTE] The comment on the respond isolation test contradicts the code around it

The comment says "Typer wraps nothing here: the exception reaches the invoker's result", but the test still wraps the call in `pytest.raises(StopHere)` and re-raises `outcome.exception`. The test works, but the comment does not describe what happens.

Reviewer: haiku

### [NOTE] ROOT_UID is redefined in several test modules

`review_agent.worker_user.constants` already defines `ROOT_UID`. The test modules `tests/container/conftest.py`, `tests/support/root_marker.py`, `tests/test_cli_worker_user.py`, and `tests/test_resolve_worker_user.py` each define their own `ROOT_UID = 0`. Importing the shared constant would keep one source.

Reviewer: haiku

### Run Digest

- Response length: 7885 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 37
- Tokens — prompt / cached / cache write / completion / reasoning: 1974963 / 1705858 / 269077 / 142021 / not computed
- Duration: 611.2 s
- Cost: $0.52
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
