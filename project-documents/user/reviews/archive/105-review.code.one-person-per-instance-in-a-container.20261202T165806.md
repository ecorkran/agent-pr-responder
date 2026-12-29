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
reviewedSha: e0deba347497c22d3f5d231e7d45d4f0f0a4ee10
reviewedBlob: f4cb515001da7d0ec048186c9fb7639067f1a222
reviewedBlobCurrent: true
injected: []
filesRead:
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/repository_env.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/workspace/admin_dir.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/worker/process_worker.py"
  - "tests/support/run_stage.py"
  - "tests/fixtures/gh-version.txt"
  - "pyproject.toml"
  - ".dockerignore"
  - "src/review_agent/process/gh_environment.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "src/review_agent/worker/child.py"
  - "project-documents/user/reviews/105-review.slice.one-person-per-instance-in-a-container.md"
  - "tests/container/test_support.py"
  - "src/review_agent/__init__.py"
searches:
  - "list_files {tests/fixtures/gh-version.txt,pyproject.toml,Dockerfile,.dockerignore,README.md,tests/__init__.py,src/review_agent/__init__.py} in /Users/manta/source/repos/manta/agent-kit"
  - "grep os\\.walk|rglob|iterdir|read_text|read_bytes|\\.open\\(|os\\.scandir|shutil\\. in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep def config_path|def state_dir|def report_errors|except ReviewAgentError|except Exception|except BaseException in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep \\bWorkspace\\(|build_isolated_env\\(|\\bWorktree\\(|end_run\\(|def run\\(|git_calls in /Users/manta/source/repos/manta/agent-kit"
  - "grep extraheader|extraHeader|Authorization|GH_TOKEN|GITHUB_TOKEN|insteadOf|x-access-token|credential in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep cwd=|worktree\\.path|paths\\.worktree in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep def failing_runner|def write_config|def recorded_calls|def comments_call|def record_of|def handed_round|def one_open|def calls\\(|def passing_reads|class FixedDatetime|def end\\(|def report\\(|^URL ?= in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^from tests|^import tests|CREDENTIAL_ADDITIONS =|^from review_agent.*import.*(recorded_calls|record_of|comments_call|handed_round|one_open|calls) in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/squadron/providers/profiles.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep def profile_credentials|os\\.environ|expanduser|Path\\.home|HOME|api_key|environ\\.get in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/providers/profiles.py"
  - "grep recorded_calls in /Users/manta/source/repos/manta/agent-kit/tests/test_cli.py"
  - "grep tests/container|test image|test stage|D11|D4\\b.*HOME|worker's HOME|providers\\.toml in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "grep def load_provider|load_user_profiles\\(|def resolve_profile in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep load_user_profiles|def load_provider|import.*load_provider in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep load_provider|load_user_profiles in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep def get_profile|load_user_profiles\\(\\)|providers_path|def providers_path|USER_PROFILES in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/providers/profiles.py"
  - "grep open_worktree|worktree\\.run\\(|\\.run\\(\\s*$|_workspace\\(|workspace\\. in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep ROOT_UID\\s*= in /Users/manta/source/repos/manta/agent-kit"
  - "grep --init|tini|zombie in /Users/manta/source/repos/manta/agent-kit"
turns: 43
promptTokens: 3724049
cachedTokens: 3422136
cacheWriteTokens: 301869
completionTokens: 157951
durationSeconds: 671.9
costUsd: 0.611743
runId: run-20261202-p6-56338924
squadronVersion: 0.24.49
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "`end_run` removes the worktree after a failed worker kill"
    location: "src/review_agent/workspace/end_run.py:40-54"
  - id: F002
    severity: concern
    category: correctness
    summary: "With a worker user, the worker child no longer reads the operator's squadron configuration"
    location: "src/review_agent/workspace/build_isolated_env.py:58"
  - id: F003
    severity: note
    category: architectural-decay
    summary: "`end_run` repeats the carry-and-log logic of `_attempt`"
    location: "src/review_agent/workspace/end_run.py:40-47"
  - id: F004
    severity: note
    category: consistency-rot
    summary: "`ROOT_UID` and `GH_CONFIG_DIR` are each defined in several places"
    location: "tests/container/conftest.py:19"
  - id: F005
    severity: note
    category: test-debt
    summary: "Two container tests check the fixture, and one has an unrelated assertion"
    location: "tests/container/test_support.py:18-19"
  - id: F006
    severity: note
    category: other
    summary: "The key list in `build_isolated_env` rebinds `value` inside a comprehension"
    location: "src/review_agent/workspace/build_isolated_env.py:63-70"
  - id: F007
    severity: note
    category: dependency-config-debt
    summary: "`uv` is pinned by tag, unlike the other images"
    location: "Dockerfile:9"
  - id: F008
    severity: pass
    category: correctness
    summary: "Root's git in a worktree never reads the worker-writable `.git` file"
    location: "src/review_agent/workspace/repository_env.py:30-39"
  - id: F009
    severity: pass
    category: correctness
    summary: "The isolation gate fails closed on the paths I traced"
    location: "src/review_agent/worker_user/resolve.py#resolve_worker_user"
  - id: F010
    severity: note
    category: test-debt
    summary: "Test body asserts something its name does not describe"
    location: "tests/container/test_support.py::test_the_switching_runner_really_runs_as_the_worker"
  - id: F011
    severity: note
    category: other
    summary: "Loop variable `value` is rebound inside the dict comprehension"
    location: "src/review_agent/workspace/build_isolated_env.py#build_isolated_env"
  - id: F012
    severity: note
    category: correctness
    summary: "`import os` removed; remaining uses in the file are outside the hunk"
    location: "tests/test_workspace_read_only.py"
  - id: F013
    severity: note
    category: other
    summary: "Imported names and helper calls in new modules could not be checked"
    location: "src/review_agent/workspace/safe_directory.py"
---

# Review: code — slice 105

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 9 findings | $0.5728 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 4 findings | $0.0390 |

## Findings

### [CONCERN] `end_run` removes the worktree after a failed worker kill

When `end_worker_processes` fails, the error is recorded and the code still runs `remove_tree(paths.worktree)` (line 54). The comment at line 41 says nothing of the worker may write while the rest is removed, and this path breaks that. After `give_tree`, the worktree is worker-owned, so a live worker can still write into it. `shutil.rmtree` works by file descriptor. The retry in `_restore_owner_permissions` (src/review_agent/workspace/file_operations.py:60-64), though, calls path-based `chmod` on directories it listed earlier. If a worker swaps one for a symlink in between, that `chmod` follows the link and adds owner bits to the target. The damage is small, and the next run kills and cleans up again, so this is mostly a gap between the comment and the behavior. Either stop worktree removal when the kill failed and keep the marker, or make the retry fd-based with `O_NOFOLLOW`, and correct the comment.

Reviewer: haiku-xhigh

### [CONCERN] With a worker user, the worker child no longer reads the operator's squadron configuration

With a worker user, `HOME` becomes the worker's home (line 58), and the worker child runs with that environment through `Worktree.run`. Squadron reads user-defined profiles from `Path.home()/.config/squadron/providers.toml` (`.venv/lib/python3.12/site-packages/squadron/providers/profiles.py:98`), merges them in `get_all_profiles` (line 167), and `get_profile` (line 171) uses them. `load_provider` calls `get_profile` (`src/review_agent/worker/child.py:60`). Before this change the child read the operator's home, so a profile defined only there now fails. The child exits non-zero, and `ProcessWorker` raises `WorkerError` with the stderr tail (`src/review_agent/worker/process_worker.py:49-52`). The failure is loud, but nothing in this diff tests it. The Claude Code SDK profile uses session credentials (profiles.py:82-84), so it loses the operator's session for the same reason. That may be the intended isolation, but it should be stated. Confirm that the container is meant to use only built-in API-key profiles, then document that or pass the configuration in explicitly.

Reviewer: haiku-xhigh

### [NOTE] `end_run` repeats the carry-and-log logic of `_attempt`

The new kill step inlines a `try`, `logger.exception`, and `failures.append`. That duplicates `_attempt` (lines 61-72). `_attempt` takes a `Callable[[Path], None]`, which is why the kill doesn't fit. Making it accept a zero-argument callable, with the path removals wrapped in `functools.partial` or a lambda, would leave one carry path.

Reviewer: haiku-xhigh

### [NOTE] `ROOT_UID` and `GH_CONFIG_DIR` are each defined in several places

`ROOT_UID = 0` is redefined at `tests/container/conftest.py:19`, `tests/container/test_give_tree.py:14`, `tests/support/root_marker.py:9`, and `tests/test_cli_worker_user.py:30`. `src/review_agent/worker_user/constants.py:4` already defines it, and the source imports that definition. The name `"GH_CONFIG_DIR"` is a constant at `src/review_agent/cli.py:45` and a literal key at `src/review_agent/workspace/build_isolated_env.py:74`. The project rule is one definition per value, so tests should import the source constant.

Reviewer: haiku-xhigh

### [NOTE] Two container tests check the fixture, and one has an unrelated assertion

`test_the_state_parent_can_be_entered_by_the_worker` only re-checks the mode the `state_parent` fixture sets, so no product behavior can make it fail. `test_the_switching_runner_really_runs_as_the_worker` ends with an assertion on `container_workspace(...).workspace` (line 37), which has nothing to do with the switching runner. Remove the first test or make it check worker behavior in the state directory. Split line 37 into its own test if it is meant to cover `container_workspace`.

Reviewer: haiku-xhigh

### [NOTE] The key list in `build_isolated_env` rebinds `value` inside a comprehension

The inner loop of the dict comprehension rebinds `value`, so one name holds the git config value in one place and the `GIT_CONFIG_VALUE_n` value in another. The result is correct, and the tests check the pairs. A plain loop over `enumerate(git_keys)` would be easier to read.

Reviewer: haiku-xhigh

### [NOTE] `uv` is pinned by tag, unlike the other images

The Python base is pinned by version and digest (line 7), and `gh` by sha256. `UV_IMAGE=ghcr.io/astral-sh/uv:0.13.5` is pinned by tag only, and that binary ships in the `base` stage the instance runs on. A tag can be moved. The comment says this is deliberate. If so, record it in the design; otherwise pin a digest.

Reviewer: haiku-xhigh

### [PASS] Root's git in a worktree never reads the worker-writable `.git` file

`Worktree._git` sets `GIT_DIR` to the admin directory read at setup, along with `GIT_COMMON_DIR`, `GIT_WORK_TREE`, and `GIT_INDEX_FILE` (`src/review_agent/workspace/worktree.py:168-181`). `read_admin_dir` reads the `.git` file before hand-over and checks that it names a directory under `clone/worktrees` (`workspace.py:235`). After `give_tree` hands the file to the worker (`workspace.py:261`), a worker that rewrites it cannot redirect root's git. I confirmed this by reading the code only. No test rewrites the `.git` file. A test that writes a `.git` pointing at another gitdir and then calls root's `tree_id()` and `changed()` would pin the property.

Reviewer: haiku-xhigh

### [PASS] The isolation gate fails closed on the paths I traced

I traced the six cases of `resolve_worker_user` against the code. An empty variable counts as unset, and root without the variable is refused before the configuration is read. `_read_answer` in `check_isolation.py` refuses an answer whose path set differs from the one asked. `examine` maps any `OSError` to no access. That is the passing answer for a hidden path and a refusal for the state directory, so a path the probe cannot examine is never treated as reachable. The check runs before any host call in `respond` and `watch` (`src/review_agent/cli.py:126`, `:204`). `end` and `report` correctly get no worker user, because `end_pull_request` takes only the run lock (`src/review_agent/end/end_pull_request.py:77`).

**Not verified:** test results, ruff and pyright output (including whether `**popen_user_arguments(run_as)` type-checks under strict pyright), the container behavior, the exact git stderr strings the container tests match on, and the Dockerfile digests and checksums.

Reviewer: haiku-xhigh

### [NOTE] Test body asserts something its name does not describe

The test is named for the switching runner, and its first half does check that the call runs as the worker (`os.getuid()` equals `worker_user.uid`). The last line, `assert container_workspace(state_parent, worker_user).workspace is not None`, does not touch the runner and only checks that a workspace can be constructed. Either the line belongs in a different test or the name should cover it.

Reviewer: haiku

### [NOTE] Loop variable `value` is rebound inside the dict comprehension

In the `numbered` comprehension, the inner `for name, value in (...)` rebinds the outer `value` from `(index, (key, value))`. The result is correct only because the two-element tuple is fully built before the inner loop rebinds `value`. `test_worker_user_environment` covers the output, but a rename (for example `setting_value`) would make the intent clearer.

Reviewer: haiku

### [NOTE] `import os` removed; remaining uses in the file are outside the hunk

The hunk removes `import os` and replaces the `pytestmark` line. The hunk covers only the first ten lines of the file, so I could not confirm that no later `os.` reference remains. If one does, the module fails with a `NameError` at import or test time. The same pattern in `tests/test_file_operations.py` looks clean from the hunk, but it is also unverified.

Reviewer: haiku

### [NOTE] Imported names and helper calls in new modules could not be checked

`write_safe_directory` imports `remove_file` from `file_operations` and `NO_REPOSITORY` from `repository_env`, and it calls `run_git` with keyword arguments. The test support also calls `RecordingRunner.git_calls()`, `Worktree.changed()`, `read_change()`, and `clone_snapshot()`, and `ExpectedCall.result`. None of these definitions appear in the diff, so they remain unconfirmed. A check of those modules would settle them.

Reviewer: haiku

### Run Digest

- Response length: 8784 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 43
- Tokens — prompt / cached / cache write / completion / reasoning: 3724049 / 3422136 / 301869 / 157951 / not computed
- Duration: 671.9 s
- Cost: $0.61
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
