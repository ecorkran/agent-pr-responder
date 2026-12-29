---
docType: review
layer: project
reviewType: slice
slice: one-person-per-instance-in-a-container
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261201
dateUpdated: 20261201
reviewedSha: a726778dc8ee179361c3d36f71d5f961999e53cb
reviewedBlob: 38441f58fcc15c2cf2da3e2ca0dc21cdd83a2db0
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md"
    chars: 37230
    sha256: eb600f195f01041aaa915491e22feea7f0d383dd03b2900e69bfe5977ab97de8
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 14935
    sha256: 157eaf75e67c37c35e3ca2beb9ebca424bd61c6aab95dfea0932f1b2dbd0dc42
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "src/review_agent/process/command_runner.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "src/review_agent/workspace/state_dir.py"
  - "src/review_agent/config/path.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/worker/process_worker.py"
  - "src/review_agent/process/__init__.py"
  - "src/review_agent/process/gh_environment.py"
  - "src/review_agent/process/runner_errors.py"
  - "src/review_agent/workspace/run_git.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/watch/watch_loop.py"
  - "tests/support/recording_runner.py"
  - "tests/support/replaying_runner.py"
  - "tests/test_workspace_worktree.py"
  - "tests/test_run_round_hand_off.py"
  - "tests/test_isolated_env.py"
  - "tests/conftest.py"
  - "pyproject.toml"
  - "src/review_agent/workspace/repository_env.py"
  - "tests/test_commit_push.py"
  - "tests/support/workspace_setup.py"
  - "src/review_agent/round/answer_in_worktree.py"
  - "src/review_agent/workspace/build_git_args.py"
  - "src/review_agent/workspace/admin_dir.py"
  - "tests/support/run_stage.py"
  - "tests/support/round_helpers.py"
  - "src/review_agent/workspace/workspace_paths.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/workspace/constants.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/workspace/read_commit_identity.py"
  - "src/review_agent/worker/child.py"
  - ".venv/lib/python3.12/site-packages/squadron/providers/profiles.py"
  - "src/review_agent/round/run_command.py"
  - "src/review_agent/round/prepare_round.py"
  - ".python-version"
  - ".gitignore"
  - "src/review_agent/end/end_pull_request.py"
  - "tests/test_imports.py"
  - "tests/test_worker_imports.py"
  - "src/review_agent/config/command.py"
  - "src/review_agent/workspace/git_version.py"
searches:
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files project-documents/user/architecture/*slices* in ."
  - "list_files {Dockerfile,.dockerignore,docs/*.md,pyproject.toml} in ."
  - "list_files src/review_agent/workspace/**/*.py in ."
  - "list_files src/review_agent/{cli.py,errors.py,process/*.py} in ."
  - "grep remove_tree|tree_id|restoring the owner|GIT_CONFIG_GLOBAL|GIT_DIR|GIT_COMMON_DIR in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep \\.run\\(|runner\\.run|CommandRunner in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep def run\\(|CommandRunner|SubprocessCommandRunner in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep Workspace\\(|build_isolated_env\\(|end_run\\(|open_worktree\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep SIGTERM|install_sigterm_handler|130|exit_code|typer.Exit in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep 130|KeyboardInterrupt|SIGTERM in /Users/manta/source/repos/manta/agent-kit"
  - "grep Popen|monkeypatch\\.setattr\\(.*subprocess|def run\\(|getuid|geteuid|os\\.getuid|pwd\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep Worktree\\(|workspace\\.home|\\.home\\b|gh_env\\(|def gh_env in /Users/manta/source/repos/manta/agent-kit"
  - "grep watching|\"run: |Would do|excludesFile|attributesFile|XDG_CONFIG|--includes|--global in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files {uv.lock,.venv/lib/python3.12/site-packages/squadron/providers/profiles.py,.venv/lib/python3.12/site-packages/claude_agent_sdk/_bundled/claude,.dockerignore,Dockerfile,docs/**} in /Users/manta/source/repos/manta/agent-kit"
  - "grep providers\\.toml|\\.claude|expanduser|Path\\.home|XDG_CONFIG_HOME|environ in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep run: |\"run:|run:\\s in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep squadron|get_profile|get_all_profiles|load_user_profiles|is_sdk_profile in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep _workspace\\.|workspace\\.|run_lock|open_worktree|read_commit_identity in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep filter|fsmonitor|hooksPath in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep name = \"claude-agent-sdk\"|name = \"squadron-ai\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep commit in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/prepare_round.py"
  - "grep head|HEAD in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/run_command.py"
  - "list_files src/review_agent/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/architecture/*slices* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review_agent/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/workspace/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep Workspace\\(|build_isolated_env\\(|\\.run\\(|CommandRunner|run_as|SubprocessCommandRunner|def run\\( in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/cli*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep Workspace\\(|build_isolated_env\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep def run\\(|class \\w*Runner\\w*|def run_git\\b|run_as in /Users/manta/source/repos/manta/agent-kit/src /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep 130|SIGTERM|install_sigterm_handler|watching in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep Worktree\\(|class .*Worktree|\\.run\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\.run\\(|run_git\\(|run_git_result\\(|remove_tree\\(|open_worktree\\( in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep 130|SIGTERM|setsid|session in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices"
  - "grep open_worktree|run_lock|Workspace|workspace in /Users/manta/source/repos/manta/agent-kit/src/review_agent/end.py"
  - "grep _workspace|geteuid|os\\.environ|monkeypatch|getuid in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep open_worktree|run_lock|def end_pull_request|workspace\\. in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "list_files {pyproject.toml,uv.lock,.python-version,.gitignore,.dockerignore,Dockerfile,docs/*.md,tests/conftest.py} in /Users/manta/source/repos/manta/agent-kit"
  - "grep name = \"(claude-agent-sdk|squadron-ai)\"\\s*\\nversion = \"[^\"]+\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep ConfigError|except |failed in /Users/manta/source/repos/manta/agent-kit/src/review_agent/watch"
  - "list_files .venv/lib/python3.12/site-packages/{squadron/providers/profiles.py,claude_agent_sdk/_bundled/*} in /Users/manta/source/repos/manta/agent-kit"
  - "grep HOME|providers\\.toml|expanduser|Path\\.home|\\.config|claude_agent_sdk|_bundled|CLAUDE_CONFIG in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep _bundled|bundled|def _find_cli|CLAUDE_CODE_EXECUTABLE|HOME in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/claude_agent_sdk"
  - "grep answer_in_worktree|run_round\\(|open_worktree|ProcessWorker\\(\\) in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "list_files {.env,.env.*,.context-forge*,*.env} in /Users/manta/source/repos/manta/agent-kit"
  - "grep def gh_env|GH_TOKEN|os\\.environ in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep \"run: |run: \\{|f\\\"run:|\\\"run:|filter in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep run: |\"run|watching|announce in /Users/manta/source/repos/manta/agent-kit/src/review_agent/watch"
  - "grep def run\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep RecordedCall\\(|ExpectedCall\\( in /Users/manta/source/repos/manta/agent-kit/tests"
turns: 137
promptTokens: 6174848
cachedTokens: 5717328
cacheWriteTokens: 457426
completionTokens: 356205
durationSeconds: 1682.0
costUsd: 1.318396
runId: run-20261202-p4-dc36e48e
squadronVersion: 0.24.48
findings:
  - id: F001
    severity: concern
    category: uncategorized
    summary: "The test stage inherits the runtime ENTRYPOINT, so its command never runs pytest"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:246"
  - id: F002
    severity: concern
    category: uncategorized
    summary: "`find_user` is not the contract the design declares"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:176"
  - id: F003
    severity: concern
    category: uncategorized
    summary: "Existing callers and test doubles the changed signatures reach are not listed"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:111"
  - id: F004
    severity: concern
    category: uncategorized
    summary: "Root's git in the worktree reads worker-writable files through the worker's HOME"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:180"
  - id: F005
    severity: concern
    category: uncategorized
    summary: "Runner errors and the probe's failures escape the handling the design names"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:199"
  - id: F006
    severity: concern
    category: uncategorized
    summary: "Walkthrough step 4 cannot run as written on a clean start"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:392"
  - id: F007
    severity: concern
    category: uncategorized
    summary: "A `docker stop` during a round is claimed in D10 but has no test or walkthrough line"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:238"
  - id: F008
    severity: concern
    category: uncategorized
    summary: "The pinning claim leaves out `git` and `tini`, which the success criterion covers"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:228"
  - id: F009
    severity: concern
    category: uncategorized
    summary: "The model sign-in location contradicts the architecture"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:183"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F010
    severity: concern
    category: uncategorized
    summary: "The design is heavier than the slice plan's 3/5 effort, and cuts are available"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md"
  - id: F011
    severity: concern
    category: uncategorized
    summary: "The default `docker build` produces the test stage"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:227"
  - id: F012
    severity: concern
    category: uncategorized
    summary: "`.dockerignore` does not keep `.env` or `.context-forge.local.toml` out of the build"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:518"
  - id: F013
    severity: concern
    category: uncategorized
    summary: "The probe and the end-of-run kill child inherit root's environment"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:209"
  - id: F014
    severity: concern
    category: uncategorized
    summary: "`end` reads the worker user and never runs anything in a worktree"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:175"
  - id: F015
    severity: concern
    category: uncategorized
    summary: "Three test doubles override `run` without `run_as`"
    location: "tests/test_commit_push.py:39"
  - id: F016
    severity: concern
    category: uncategorized
    summary: "The existing CLI tests fail when the suite runs as root"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:343"
  - id: F017
    severity: concern
    category: uncategorized
    summary: "The design says staging runs \"with filters off\"; the code does not turn filters off"
    location: "src/review_agent/workspace/build_git_args.py:18"
  - id: F018
    severity: concern
    category: uncategorized
    summary: "Walkthrough step 8 puts shell syntax in front of an argument-list command"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:441"
  - id: F019
    severity: concern
    category: uncategorized
    summary: "A stop during a round waits for cleanup, so exit 130 is not guaranteed"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:238"
  - id: F020
    severity: note
    category: uncategorized
    summary: "`end` resolves the worker user but never opens a worktree"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:175"
  - id: F021
    severity: note
    category: uncategorized
    summary: "The probe's environment and working directory are unspecified"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:203"
  - id: F022
    severity: note
    category: uncategorized
    summary: "The worker's uid is never given"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:146"
  - id: F023
    severity: note
    category: uncategorized
    summary: "Two test cases are missing for the start-of-run kill and the symlink read"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md#test-cases"
  - id: F024
    severity: note
    category: uncategorized
    summary: "Moving from a plain watcher to the container is not covered"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:252"
  - id: F025
    severity: note
    category: uncategorized
    summary: "The design misdescribes what the code turns off, and omits root's git reads"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:119"
  - id: F026
    severity: note
    category: uncategorized
    summary: "`build_isolated_env` takes a git configuration path it ignores without a worker user"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:287"
  - id: F027
    severity: note
    category: uncategorized
    summary: "The new `worker_user/` package sits outside the architecture's subsystems"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md#component-structure"
  - id: F028
    severity: note
    category: uncategorized
    summary: "IsolationError's base class is not stated"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:108"
  - id: F029
    severity: note
    category: uncategorized
    summary: "Nothing in the design creates the state directory before the check"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:126"
  - id: F030
    severity: note
    category: uncategorized
    summary: "\"Nothing new is stored\" conflicts with the new `isolation/gitconfig`"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:140"
  - id: F031
    severity: note
    category: uncategorized
    summary: "The `/root/.config` row says \"belongs to root\" for a bind mount, which is not true on Linux"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:216"
  - id: F032
    severity: note
    category: uncategorized
    summary: "The venv's interpreter path and the worker child's start are not checked"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:227"
  - id: F033
    severity: note
    category: uncategorized
    summary: "The `gh` version is not named, and only arm64 was checked"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:228"
  - id: F034
    severity: note
    category: uncategorized
    summary: "The Squadron citation does not show where the Claude Code session lives"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:87"
  - id: F035
    severity: note
    category: uncategorized
    summary: "The `GH_TOKEN` host-coverage claim is not checked"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:222"
  - id: F036
    severity: note
    category: uncategorized
    summary: "D10 overstates the exit on a bad configuration"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:239"
  - id: F037
    severity: note
    category: uncategorized
    summary: "A kill partway through `give_tree` has no test line"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:188"
  - id: F038
    severity: note
    category: uncategorized
    summary: "Frontmatter `dateUpdated` is later than today"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:11"
  - id: F039
    severity: note
    category: uncategorized
    summary: "`worker_user/` and `worker/` are easy to confuse"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:101"
  - id: F040
    severity: pass
    category: uncategorized
    summary: "The design matches the architecture's boundary and the plan's scope"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md#technical-scope"
  - id: F041
    severity: pass
    category: uncategorized
    summary: "Most of the design's claims about existing code are correct"
    location: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md#interfaces-required"
---

# Review: slice — slice 105

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 18 findings | $0.6432 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 29 findings | $0.6703 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 25 → 19 findings | $0.0049 |

## Findings

### [CONCERN] The test stage inherits the runtime ENTRYPOINT, so its command never runs pytest

Line 231 sets `ENTRYPOINT ["tini", "--", "review-agent"]` on the runtime stage. Line 246 says the `test` stage's command "runs `pytest tests/container`". A stage inherits ENTRYPOINT unless it resets it, so a `CMD ["pytest", "tests/container"]` runs as `tini -- review-agent pytest tests/container`, which Typer rejects. Walkthrough step 2 (line 374, `docker run --rm {caps} review-agent-test`) therefore runs no tests. There is a second effect: with pytest as PID 1 nothing reaps killed processes, so the "gone after the run" test (line 479) would see zombies. Fix: the test stage resets ENTRYPOINT and runs under the same reaper, and that test checks for reaped processes.

Reviewer: haiku-xhigh, run 1

### [CONCERN] `find_user` is not the contract the design declares

Line 176 says `find_user` is `pwd.getpwnam`. The declared type (line 274) is `Callable[[str], OsUser | None]`. `pwd.getpwnam` returns a `struct_passwd`, not an `OsUser`, and raises `KeyError` for an unknown name instead of returning None. The row "names no user" (line 171; test line 464) would therefore raise a `KeyError`. `report_errors` (`cli.py:73-80`) catches only `ReviewAgentError` and `BrokenPipeError`, so the user gets a traceback rather than `error:` naming the value. The design should name the wrapper that builds `OsUser` from `pw_uid`, `pw_gid` and `pw_dir` and maps `KeyError` to None.

Also raised in run 2: "`find_user` cannot return `None` for an unknown name" (project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:176)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Existing callers and test doubles the changed signatures reach are not listed

The component table lists only `tests/support/ (changed)`. The changed signatures reach more code:
- `Workspace.__init__` gains a required `worker_user` (line 292). Eleven constructions: `src/review_agent/cli.py:221`, `tests/support/workspace_setup.py:69`, `tests/test_round_helpers.py:80,84`, `tests/test_run_round.py:75,97,134`, `tests/test_workspace_lock.py:43,105,148,164`.
- `build_isolated_env` gains parameters (line 285): `tests/test_isolated_env.py:43,59,65`, `tests/test_process_worker.py:28,57`, `tests/test_worktree.py:27`, `tests/support/git_repos.py:24`, `tests/support/round_setup.py:24`.
- The `Worktree` constructor gains the worker user: `tests/test_process_worker.py:30`, `tests/test_worktree.py:28`, `tests/support/round_setup.py:25`.
- `end_run` changes (line 107), and `tests/test_run_round_hand_off.py:236-244` stubs it with the current five-argument signature.
- `CommandRunner.run` gains `run_as`. Overrides without it fail pyright strict and fail at runtime once `Worktree.run` passes `run_as`: `tests/test_workspace_worktree.py:224` (`FailingWorktreeAdd`), `tests/test_commit_push.py:39` (`PushTimesOut`), `tests/support/round_helpers.py:96` (`PushThenTimeout`). The pyright criterion (line 343) fails until they change.
The design should list these, or state that every caller of a changed signature is updated in the same task.

Also raised in run 2: "Changing `build_isolated_env`, `Workspace` and `Worktree` breaks about twenty existing call sites the design does not list" (project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:287)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Root's git in the worktree reads worker-writable files through the worker's HOME

D4 gives the whole isolated environment the worker's `HOME` (line 180). Root uses that same environment for its git calls in the worktree: `Worktree._git` (`worktree.py:158-171`), `worktree add` (`workspace.py:183-187`), and the staging, diff and commit-tree calls. `GIT_CONFIG_GLOBAL` replaces `~/.gitconfig` and the global XDG config, but not git's default excludes and attributes files: `core.excludesFile` defaults to `$XDG_CONFIG_HOME/git/ignore`, `core.attributesFile` to `$XDG_CONFIG_HOME/git/attributes`, each falling back to `$HOME/.config/git/...`. `build_isolated_env` sets neither (`build_isolated_env.py:37-47`). `/home/worker` is a volume the worker writes (line 217), and it persists across rounds (line 519). An ignore rule written there hides new files from root's `git add --all`. An attributes rule such as `text` changes the bytes staged. Either way, the checks can run on a tree that differs from the commit. Fix: give root's calls a root-owned `XDG_CONFIG_HOME`, or set `core.excludesFile` and `core.attributesFile` to the null device through `GIT_CONFIG_COUNT`, in the isolated environment.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Runner errors and the probe's failures escape the handling the design names

D6 says `end_worker_processes` raises `WorkspaceError` and that at the end its failure is "carried in `end_run`'s list ... which still run" (line 199). `end_run` catches only `WorkspaceError` (`end_run.py:57`). The runner raises `CommandTimedOutError` and `CommandStartError` (`runner_errors.py`), which are `ReviewAgentError`s but not `WorkspaceError`s. The design does not say to wrap them, as `run_git_result` does (`run_git.py:36-38`). So a kill child that times out at the end propagates out of `end_run` and skips the worktree, index and marker removal, which breaks the test at line 481. The next run then discards the clone as a leftover marker. The probe has the same gap: its start failure or timeout is not the `IsolationError` line 206 promises. Neither child has a timeout value. The base class of `IsolationError` is also unstated, and `report_errors` prints `error:` only for `ReviewAgentError` subclasses, which walkthrough step 3 depends on. Fix: wrap the runner's errors in the named error as `run_git` does, give both children explicit timeouts, and state that `IsolationError` subclasses `ReviewAgentError`.

Also raised in run 2: "A runner error from the end kill skips the end steps" (src/review_agent/workspace/end_run.py:57)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Walkthrough step 4 cannot run as written on a clean start

Step 4 makes only `{config}/review-agent/` (line 388), then runs `git config --file /root/.config/git/config user.name` (line 392) and the same for the email (line 393). `git config --file` does not create missing parent directories, so the first call fails on a clean start with "could not lock config file ... No such file or directory" (git's behaviour; not run here). The step should create `{config}/git/` first, and D12 should say so.

Also raised in run 2: "Walkthrough step 4 writes into `{config}/git/`, which the step never creates" (project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:392)

Reviewer: haiku-xhigh, run 1

### [CONCERN] A `docker stop` during a round is claimed in D10 but has no test or walkthrough line

D10 says a running round "is a killed run" and that Docker's default wait "is enough, because the watcher does not finish a round first". On SIGTERM the code does more than that: `install_sigterm_handler` raises `KeyboardInterrupt` (`watch_loop.py:50-52`), the runner kills the worker's group (`subprocess_runner.py:52-55`), and `open_worktree` runs the end steps (`workspace.py:128-134`), which can take two 5-second reaps and a worktree removal. A stop during a round is a normal-use path (a host reboot under `unless-stopped`). Test Cases (lines 458-483) and walkthrough step 9 (an idle watcher only) do not check it. Fix: add a Test Cases line: "`docker stop` during a round: exit 130; the worker's processes are gone; the worktree and marker are removed; the round record stays started for the next poll." If cleanup outlasts the grace period, the marker and worktree remain for the next run to clear, so the "enough" claim should be checked by that line.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The pinning claim leaves out `git` and `tini`, which the success criterion covers

D9 pins the base image, `uv` and `gh` (line 228). `git` and `tini` come from Debian's apt (line 227) and are unpinned. Line 349 requires that "every base image, binary and package in the `Dockerfile` is pinned". An unpinned apt install can change git without a Dockerfile change, which would break the version Interfaces Required checked (2.47.3, line 77). Fix: pin the apt versions, or narrow line 349.

Also raised in run 2: "Pinning covers the base image, `uv` and `gh`, but not `git` or `tini`" (project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md:228)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The model sign-in location contradicts the architecture

D4 (line 183) and D8 (line 217) put the model sign-in in `/home/worker`, which the worker owns. The architecture's Identity and Deployment section says "the sign-ins are in root's home" (architecture line 96). The architecture's own line 37 gives the worker the model credentials, so the architecture sentence is the loose one, but as written the two documents disagree on where the credential lives. Choose one: amend the architecture so that host sign-ins sit under root's home and the model session sits with the worker, or change the design.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The design is heavier than the slice plan's 3/5 effort, and cuts are available

Cut or defer before implementation:
- The `claude` link in D9 (line 229). It exists only so step 4 (line 394) can say `--entrypoint claude`. Use the full path in that one command.
- `tini` baked into the image (lines 231, 237). `docker run --init` gives the same reaping and signal forwarding without a pinned package, an ENTRYPOINT, or the test-stage conflict in the first finding. If it is used, D10 and the documented command change.
- The GH_TOKEN bullet (line 222). It is a second way to supply a host sign-in that no criterion needs. Leave it to the docs or cut it.
- Interfaces Required (lines 77-89). Keep the observations the decisions rest on. Move the Docker Desktop and Debian version strings, and the "From earlier slices" list (line 89, which restates other slices), to the DEVLOG.
- Mitigation bullet 2 (line 495) and the first Special Considerations bullet (line 518) restate D9 and D4.
- The `end` check (see the note on `end` below).
The slice plan gives 3/5. Two new child processes, a six-row resolver, a Pydantic probe, three volumes, twelve decisions, 24 test lines and a nine-step walkthrough are more than that. Cut the list above or re-estimate.

Also raised in run 2: "The design is heavier than the slice needs" (project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The default `docker build` produces the test stage

Docker builds the last stage in a Dockerfile unless `--target` is given. D9 lists `test` last and gives it its own command (line 246: "its command runs `pytest tests/container`"). Walkthrough step 1 runs `docker build -t review-agent .` (line 365), and the instance command (lines 302-309) passes no arguments. If `test` is last, the `review-agent` image has CMD pytest, not `watch`. The instance then runs `review-agent pytest tests/container` and fails. The Dockerfile must end with `runtime`, or every documented build must say `--target runtime`. The design says neither.

Reviewer: haiku-xhigh, run 2

### [CONCERN] `.dockerignore` does not keep `.env` or `.context-forge.local.toml` out of the build

The `.dockerignore` keeps `.git`, `.venv`, caches and `project-documents` out (lines 53, 518). `.gitignore` names `.env` and `.context-forge.local.toml` as local files (`.gitignore:1-2`), which is the project's convention for local secrets. A build from a checkout that copies the tree bakes such a file into a layer under `/opt`, which is normally mode 755 and so readable by the worker user. That defeats the rule the slice exists to enforce (architecture line 47). No `.env` exists in the repo today, so the leak is latent. Add both names to `.dockerignore`, and have the Dockerfile copy only what the build needs.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The probe and the end-of-run kill child inherit root's environment

D7 says a token in the parent's environment needs no check, because "the worker's environment is built from nothing" (line 209). But `check_worker_isolation` (line 277) and `end_worker_processes` (line 282) take no environment. `SubprocessCommandRunner` passes `env=None` to `Popen` as "inherit" (`src/review_agent/process/subprocess_runner.py:81`). Unless the implementer passes one, both children run as the worker user with root's full environment: `GH_TOKEN`, `HOME=/root`, and the rest. Neither child needs them, and the stated invariant does not hold for them. Add the isolated environment to both signatures, and test that the probe's environment equals `build_isolated_env`'s output.

Reviewer: haiku-xhigh, run 2

### [CONCERN] `end` reads the worker user and never runs anything in a worktree

Line 175 says `respond`, `end` and `watch` resolve the worker user, and that `findings` and `report` run nothing in a worktree. `end` runs nothing in a worktree either. `end_pull_request` takes only `workspace.run_lock()` (`src/review_agent/end/end_pull_request.py:77`). The only `open_worktree` callers are `run_round.py:165` and `answer_in_worktree.py:57`. Under the design's own rule, `end` should not read the variable. As written, root `end` without the variable is refused (line 462 applies), and the probe runs for nothing. Drop `end` from line 175 and from the start of the data flow (line 123), or name what `end` runs in the worker's environment.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Three test doubles override `run` without `run_as`

The design says the recording and replaying runners take `run_as` (line 111), and that `Worktree.run` is the only caller that passes it (line 158). Three more test classes override `CommandRunner.run` with the old signature: `PushTimesOut` (`tests/test_commit_push.py:39`), `PushThenTimeout` (`tests/support/round_helpers.py:96`) and `FailingWorktreeAdd` (`tests/test_workspace_worktree.py:224`). In any test that routes a worktree command through them, a call from `Worktree.run` with `run_as=` raises `TypeError`. Unless `Worktree.run` omits the keyword when there is no worker user, those fail on a plain machine too. Update the three overrides, and state whether `Worktree.run` passes `run_as=None` or omits it.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The existing CLI tests fail when the suite runs as root

`_workspace(runner)` runs before `run_round` in `respond` (`src/review_agent/cli.py:123`), before `Watcher` in `watch` (`cli.py:203`), and before `end_pull_request` in `end` (`cli.py:163`). The design makes that call refuse under root with no variable (line 462). The CLI tests stub the round (`tests/test_cli_respond.py:180`, `tests/test_cli_watch.py:114`) but still pass through `_workspace`. On a root machine or a root CI runner they fail with `IsolationError`. The suite already skips root-sensitive tests (`tests/test_file_operations.py:12`), so this pattern exists. Line 343 requires `uv run pytest` to pass with zero errors, and the design does not say how these tests pass as root. Have the tests set the variable through a fixture, or pass the resolved user into the CLI.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The design says staging runs "with filters off"; the code does not turn filters off

Line 119 says root "stages the files with hooks and filters off (slice 102, D4)". `build_git_args` turns off hooks and fsmonitor only (`build_git_args.py:18-24`). The code also says staging runs filters: "Staging runs git's filters, so a clone whose configuration changed is not read at all" (`src/review_agent/round/prepare_round.py:120`). The worker controls the worktree's `.gitattributes`. A `filter=` name it picks is looked up in the person's clone configuration, and root would run that filter on worker-written content. The design's argument that root "never executes anything from the worktree" (line 119 and the mitigation at line 494) depends on this. Either disable filters for root's staging, and say how, or correct the claim and state the residual risk.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Walkthrough step 8 puts shell syntax in front of an argument-list command

Commands are argument lists, "never a shell string" (`src/review_agent/config/command.py:1`). The step adds `setsid sleep 600 >/dev/null 2>&1 &` in front of slice 103's `setup` command. Redirection and `&` mean nothing in an argument list. As an argument list, `setsid sleep 600` keeps the output pipes open, and the runner then reports a timeout (`subprocess_runner.py:129-142`). The step works only if the configured setup is already `sh -c` with that string. Write the step's `setup` as an explicit `["sh", "-c", "..."]` list.

Reviewer: haiku-xhigh, run 2

### [CONCERN] A stop during a round waits for cleanup, so exit 130 is not guaranteed

Line 238 says `docker stop` ends the watcher "at once with exit code 130". The SIGTERM handler raises `KeyboardInterrupt` (`src/review_agent/watch/watch_loop.py:50-52`). `open_worktree`'s `except BaseException` runs `_end` before the error leaves (`src/review_agent/workspace/workspace.py:128-131`). That cleanup kills the group, takes the snapshot and removes the worktree, which can be large after the checks. Docker's default wait is 10 seconds. After that it sends SIGKILL, and the exit code is 137. Success criterion line 338 and walkthrough step 9 check only an idle stop, so they will not catch this. State the cleanup's bound, set `docker stop --time` in the documentation, or limit the 130 claim to a stop with no round running.

Reviewer: haiku-xhigh, run 2

### [NOTE] `end` resolves the worker user but never opens a worktree

Line 175 has `respond`, `end` and `watch` resolve and check the worker user. `end` takes only the run lock (`end_pull_request.py:77`) and never opens a worktree, so the refusal and the probe do nothing for it. Drop `end` from line 175 and from the Data Flow (line 123), or say what `end` runs as the worker.

Reviewer: haiku-xhigh, run 1

### [NOTE] The probe's environment and working directory are unspecified

D7 says the probe runs "as the worker user" and that the worker's environment is "built from nothing" (line 209). With no `env`, `CommandRunner.run` gives the child the parent's whole environment (`subprocess_runner.py:81`), including `HOME=/root` and any `GH_TOKEN`. The probe should run under the environment `build_isolated_env` builds for the worker, so that what it measures is what the worker sees. Name that environment in D7.

Reviewer: haiku-xhigh, run 1

### [NOTE] The worker's uid is never given

Line 146 says "a fixed uid" without a number. The uid decides who owns the `/home/worker` volume (line 217). A rebuild that changes it leaves the sign-in and caches owned by the old uid. Name the number in D9 next to the username.

Reviewer: haiku-xhigh, run 1

### [NOTE] Two test cases are missing for the start-of-run kill and the symlink read

No line asserts the start half of D6: a process a killed earlier run left behind is ended before the next run makes its worktree. No line reads through a worktree symlink to a sign-in: line 475 checks ownership only. The kernel should deny that read because `/root` is 700, but the design's central claim (line 188) depends on it. Add one line for each.

Reviewer: haiku-xhigh, run 1

### [NOTE] Moving from a plain watcher to the container is not covered

A person moving from the slice 103 watcher to the container could run both. They have separate state directories, so the run lock does not span them, and two rounds could start. The architecture's risk at line 110 covers a run by hand, not two watchers. D12 should say to stop the plain watcher first, and the walkthrough does not cover an existing installation.

Reviewer: haiku-xhigh, run 1

### [NOTE] The design misdescribes what the code turns off, and omits root's git reads

Line 119 says root "stages the files with hooks and filters off (slice 102, D4)". `build_git_args` turns off hooks and fsmonitor only (`build_git_args.py:18-24`). Slice 102's D4 concerns ignoring a worker-written `.git` file so that its filter does not run. The "three things" list also omits root's `tree_id`, `changed`, `read_change` and `commit_change` git calls in the worktree (`worktree.py:79-109`). The claim that root "never executes anything from the worktree" therefore depends on git not reading worker-chosen configuration. Name the reads and the mechanism.

Reviewer: haiku-xhigh, run 1

### [NOTE] `build_isolated_env` takes a git configuration path it ignores without a worker user

`git_global_config: Path` is required (line 287), yet without a worker user the value stays the null device (line 181). Make it `Path | None`, set only with a worker user, or derive it inside the function from `gh_config_dir`.

Reviewer: haiku-xhigh, run 1

### [NOTE] The new `worker_user/` package sits outside the architecture's subsystems

The architecture lists nine subsystems (architecture lines 31-41). `worker_user/` holds OS-user resolution, the isolation probe and process ending, which belong to the Workspace subsystem or the process layer. Its name also collides with the architecture's "Worker", the one part that uses Squadron. `worker_user/end_processes.py` would raise a workspace error from outside `workspace/`. Name the owning subsystem in the table, or move the files under `workspace/` and `process/`.

Reviewer: haiku-xhigh, run 1

### [NOTE] IsolationError's base class is not stated

`report_errors` catches `ReviewAgentError` only (`cli.py:78`). If `IsolationError` does not subclass it, the refusals print a traceback instead of the `error:` line that steps 3 and 5 expect. Say so in D3.

Reviewer: haiku-xhigh, run 2

### [NOTE] Nothing in the design creates the state directory before the check

Line 126 says the state directory is created in step 2. `_workspace` only computes the path (`cli.py:221`). `run_lock` creates it later, under the lock. In the container the volume always exists, so the effect is small. Name the function, or say the mount is required.

Reviewer: haiku-xhigh, run 2

### [NOTE] "Nothing new is stored" conflicts with the new `isolation/gitconfig`

Line 140 says nothing new is stored, then describes a file the design creates and rewrites on every run. Reword the line.

Reviewer: haiku-xhigh, run 2

### [NOTE] The `/root/.config` row says "belongs to root" for a bind mount, which is not true on Linux

On Linux a bind mount keeps the host owner, as line 81 and step 5 say. D7 covers it. The table should say the owner is whoever the host gives the directory.

Reviewer: haiku-xhigh, run 2

### [NOTE] The venv's interpreter path and the worker child's start are not checked

If `uv sync` used a managed Python under `/root` (mode 700), the venv's interpreter would be unreachable for the worker. With `.python-version` set to 3.12 and the `python:3.12-slim` base, uv should find the system interpreter, but the design does not say so. Line 233 says the worker child "works as the worker user unchanged," and no check in Interfaces Required covers it. The container tests would catch it. Name the interpreter location in the Dockerfile.

Reviewer: haiku-xhigh, run 2

### [NOTE] The `gh` version is not named, and only arm64 was checked

Line 228 says `gh` is "the version the project's tests are recorded against" without naming it. Slice 102 records `gh` 2.102.0 (`project-documents/user/slices/102-slice.write-the-round.md:81`). Name it. Line 77 checked arm64 only, and the person's LAN machine may be amd64. The checksum is per architecture (line 228).

Reviewer: haiku-xhigh, run 2

### [NOTE] The Squadron citation does not show where the Claude Code session lives

`squadron/providers/profiles.py:96-98` shows `providers.toml` under `Path.home()`. Lines 83 of that file say only that the SDK profile uses "active Claude Code session credentials." Nothing there says where the session is kept. The claim that it lives under `HOME` comes from Claude Code's behavior, which is not checked, and line 88 lists the sign-in as unchecked. Cite that, not `profiles.py`.

Reviewer: haiku-xhigh, run 2

### [NOTE] The `GH_TOKEN` host-coverage claim is not checked

"`gh` uses it for github.com and for a `ghe.com` host alike" is a claim about `gh`, not about this code, and Interfaces Required does not cover it. Check it, or leave it for the documentation.

Reviewer: haiku-xhigh, run 2

### [NOTE] D10 overstates the exit on a bad configuration

"whose configuration does not load, exits 1" holds at startup. `watch` raises `ConfigError` before the loop (`src/review_agent/watch/watch_loop.py:34-35`). Mid-run, `watcher.py:74-78` logs the error and returns `failed=True`, and the loop keeps polling. Limit the claim to startup.

Reviewer: haiku-xhigh, run 2

### [NOTE] A kill partway through `give_tree` has no test line

A kill between chown steps leaves a worker-owned worktree. The next run's `_prepare` removes it as root (`src/review_agent/workspace/workspace.py:171-181`). That handling is correct. The design does not name it, and no Test Cases line covers it. Add one line: "a worktree left worker-owned by a killed run is removed by the next run."

Reviewer: haiku-xhigh, run 2

### [NOTE] Frontmatter `dateUpdated` is later than today

`dateUpdated: 20261202`, and today is 20261201. Correct the date.

Reviewer: haiku-xhigh, run 2

### [NOTE] `worker_user/` and `worker/` are easy to confuse

`worker/` is the subsystem that imports Squadron (architecture Subsystem 5). `worker_user/` holds the OS-user checks. The architecture uses "worker" for the model process only. A name such as `run_user/` would avoid the clash.

Reviewer: haiku-xhigh, run 2

### [PASS] The design matches the architecture's boundary and the plan's scope

It covers plan entry 6 (`project-documents/user/architecture/100-slices.review-loop.md:24`): the image, configuration and sign-ins kept outside it, the worker as a second user, and instance documentation. It excludes the corporate service and slice 106, as the plan and architecture (line 95) do. It decides the removal question the plan's note assigns to it (plan line 37; design D1, D5). The new packages depend downward, with no cycle. The boundary matches architecture lines 47 and 96.

Reviewer: haiku-xhigh, run 2

### [PASS] Most of the design's claims about existing code are correct

Checked against the code: the worker child already runs as `sys.executable -I -m review_agent.worker.child` through `Worktree.run` (`src/review_agent/worker/process_worker.py:23-25, 41`). `state_dir` honours an absolute `XDG_STATE_HOME` (`workspace/state_dir.py:13-22`). `config_path` uses `Path.home()` (`config/path.py:10`). The worktree path depth in step 6 matches `workspace/workspace_paths.py:57-68`. `remove_tree` retries only after a failure and never follows a link (`workspace/file_operations.py:42-70`). `tree_id` exists (`workspace/worktree.py:79`). `GIT_DIR` names the repository for root's calls (`workspace/repository_env.py:30-39`). `gh_env` passes the whole parent environment, so `GH_TOKEN` reaches root's `gh` calls (`host/gh_calls.py:42-44`). `SIGTERM` raises `KeyboardInterrupt`, and `watch` exits 130 (`watch/watch_loop.py:50-52`, `tests/test_cli_watch.py:172`). The `watching` and `run` lines exist (`watch/watcher.py:63`, `watch/line_labels.py:11`). The git floor is 2.32 (`workspace/constants.py:7`), so Debian's 2.47.3 passes. `claude-agent-sdk` 0.2.189 and `squadron-ai` 0.24.38 match `uv.lock`.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 28136 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 137
- Tokens — prompt / cached / cache write / completion / reasoning: 6174848 / 5717328 / 457426 / 356205 / not computed
- Duration: 1682.0 s
- Cost: $1.32
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

Resolved 20261201 in `105-slice.one-person-per-instance-in-a-container.md`; `cf validate design` passes.

- **F001** (test stage inherits the entrypoint): changed. The `test` stage sets its own `ENTRYPOINT ["pytest"]` and `CMD ["tests/container"]` and is run with `--init`, so killed processes are reaped (D11).
- **F002** (`find_user` contract): changed. D3 and the contracts name `find_os_user`, which builds the `OsUser` from `pwd.getpwnam` and returns none for an unknown name; one test line added.
- **F003** (callers and doubles not listed): changed. The component table says every caller of a changed signature and every `CommandRunner.run` override changes in the task that changes the signature, and names the three overrides.
- **F004** (root's git reads the worker's home): changed. With a worker user the isolated environment sets `core.excludesFile` and `core.attributesFile` to the null device (D4); one container test line added.
- **F005** (runner errors and probe failures escape): changed. `end_worker_processes` and `check_worker_isolation` catch the runner's errors and raise their named error, both children share one named timeout, and `IsolationError` is a `ReviewAgentError` (D3, D6, D7); two test lines amended.
- **F006** (step 4 on a clean start): changed. Step 4 makes `{config}/git/` too, and names `{config}/review-agent/` as where `config.toml` goes.
- **F007** (stop during a round has no test): changed. One container test line added for an interrupt during a command in the worktree.
- **F008** (`git` and `tini` unpinned): changed. `tini` is gone (F010). D9 says `git` is the base image's Debian package and why it is not pinned further, and the criterion is narrowed to the base image, `uv` and `gh`.
- **F009** (model sign-in against the architecture): changed. The architecture now says the host sign-ins are in root's home and the model sign-in in the unprivileged user's; D1 says the same.
- **F010** (heavier than 3/5): changed. Cut: the `claude` link (step 4 uses the full path), `tini` in the image (`docker run --init`), the `GH_TOKEN` bullet, the version strings and the "From earlier slices" list in Interfaces Required, the fallback sentence of the second mitigation, the `.dockerignore` bullet of Special Considerations, and `end`'s check. Effort stays 3/5.
- **F011** (default build makes the test stage): changed. `runtime` is the last stage, built from a shared `base` stage that `test` also uses (D9).
- **F012** (`.dockerignore` and local secret files): changed. `.dockerignore` excludes everything and allows `pyproject.toml`, `uv.lock`, `src/` and `tests/` (D9).
- **F013** (probe and kill child inherit root's environment): changed. Both take the isolated environment; `Workspace.check_isolation` builds it as `open_worktree` does (D6, D7); one test line added.
- **F014** (`end` reads the worker user): changed. Only `respond` and `watch` resolve and check it; `end` builds its workspace with no worker user (D3, Data Flow).
- **F015** (three doubles without `run_as`): changed, with F003. D2 says `Worktree.run` always passes `run_as`, none without a worker user.
- **F016** (CLI tests as root): changed. `respond` and `watch` resolve through one function in `cli.py`, which `tests/conftest.py` replaces for the suite (D3); the criterion says the suite passes as root.
- **F017** (filters are not off): changed. The claim is corrected: staging runs filters, a filter runs only when the clone's configuration defines it, and the worker user cannot write that configuration in the container (Component Structure).
- **F018** (shell syntax in step 8): changed. Step 8 gives `setup` as an explicit `["sh", "-c", "…"]` list.
- **F019** (exit 130 not guaranteed): changed. D10 limits the 130 claim to a stop between rounds or one whose cleanup ends inside `--stop-timeout 60`, which the documented command now passes, and says what happens otherwise; the criterion and step 9 are limited to no round running.
- **F020** (note, `end`): resolved by F014.
- **F021** (note, probe environment): resolved by F013.
- **F022** (note, uid not given): no change; a note, and nothing in the text is wrong.
- **F023** (note, two test cases): no change; a note asking for added material.
- **F024** (note, moving from a plain watcher): no change; a note asking for added material.
- **F025** (note, what the code turns off): corrected with F017; the paragraph now names root's git calls.
- **F026** (note, unused path argument): no change; a note, and the signature is not wrong.
- **F027** (note, `worker_user/` outside the subsystems): no change; a note.
- **F028** (note, `IsolationError`'s base): resolved by F005.
- **F029** (note, who creates the state directory): resolved by F013; `Workspace.check_isolation` creates it with `make_directory`.
- **F030** (note, "nothing new is stored"): corrected; State Management names `isolation/gitconfig`.
- **F031** (note, owner of `/root/.config`): corrected in D8's table.
- **F032** (note, interpreter path): no change; a note, and the container tests cover it.
- **F033** (note, `gh` version and arm64): no change; a note. The platform strings were removed under F010.
- **F034** (note, Squadron citation): corrected. Interfaces Required cites what `profiles.py` says and marks where Claude Code keeps its session as not checked; D4 follows.
- **F035** (note, `GH_TOKEN` claim): removed with the bullet under F010.
- **F036** (note, exit on a bad configuration): corrected; D10 says "at startup".
- **F037** (note, kill partway through `give_tree`): no change; a note asking for added material.
- **F038** (note, `dateUpdated`): corrected to 20261201.
- **F039** (note, `worker_user/` and `worker/`): no change; a note.
- **F040** (pass): no change.
- **F041** (pass): no change.
