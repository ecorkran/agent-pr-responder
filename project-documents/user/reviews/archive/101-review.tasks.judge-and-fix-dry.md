---
docType: review
layer: project
reviewType: tasks
slice: judge-and-fix-dry
targetKind: slice
rulesSource: project
conventionsSource: none
projectRules: []
project: review-agent
verdict: FAIL
verdictSource: derived
sourceDocument: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261125
dateUpdated: 20261125
reviewedSha: 6d95b3b49384d8a3939c63c6146f03a3f9c174ac
reviewedBlob: 1e8e0b1647b048fc872c2d34e268c60325ccffb5
reviewedBlobCurrent: true
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 97
injected:
  - key: input
    path: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md"
    chars: 51119
    sha256: 70f8bfe3d66264a98eb17c099da3b43f6ee3d7d280db6d9802f7c27ae4bf8e5c
    whole: true
  - key: against
    path: "project-documents/user/slices/101-slice.judge-and-fix-dry.md"
    chars: 56664
    sha256: cb2c6c62805400aff92de4df52bbd74242d7325c9e19348a538ce0003c80f3c2
    whole: true
filesRead:
  - "pyproject.toml"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/process/command_runner.py"
  - "tests/support/replaying_runner.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/path.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/target.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/github_responses/pull_request_node.py"
  - "src/review_agent/host/github_mapping.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/host/github_responses/__init__.py"
  - "src/review_agent/host/port/operator.py"
  - "tests/test_findings_report.py"
  - "tests/test_github_queries.py"
  - "tests/test_github_calls.py"
  - "tests/test_imports.py"
  - "tests/support/gh.py"
  - "tests/fixtures/github/pull-request.json"
  - "tests/test_github_responses.py"
  - "tests/test_github_host.py"
  - "tests/test_review_state.py"
  - "tests/test_config.py"
  - "tests/test_cli.py"
  - "src/review_agent/cli.py"
  - "tests/test_process.py"
  - "tests/test_replaying_runner.py"
  - "src/review_agent/process/__init__.py"
  - "tests/load/test_subprocess_output_load.py"
  - "tests/test_target.py"
  - "src/review_agent/findings/finding.py"
  - "src/review_agent/findings/select.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/logins.py"
  - "src/review_agent/findings/finding_comment.py"
  - "src/review_agent/findings/finding_selection.py"
  - "src/review_agent/round_record/parse.py"
  - "project-documents/user/notes/100-squadron-interfaces.review-agent.md"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/pr/composer.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/tools/effective.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/providers/sdk/tool_names.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/cli/commands/review.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/review/git_utils.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/cli/commands/cwd_resolution.py"
  - "tests/test_cli_smoke.py"
  - "tests/load/test_github_paging_load.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/core/models.py"
  - "/Users/manta/.local/share/uv/python/cpython-3.13.17-macos-aarch64-none/lib/python3.13/subprocess.py"
searches:
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files pyproject.toml in ."
  - "list_files tests/fixtures/**/* in ."
  - "grep def |^class |^[A-Z_]+ = in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep squadron in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/composer.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/project-guides/rules/python.md in ."
  - "list_files **/DEVLOG.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep integration_branch|cf config in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/*100-squadron* in /Users/manta/source/repos/manta/agent-kit"
  - "grep squadron-ai|squadron in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib"
  - "list_files src/squadron/**/composer.py in /Users/manta/source/repos/manta/squadron"
  - "list_files **/review/git_utils.py in /Users/manta/source/repos/manta/squadron"
  - "grep _exit_on|def review_code|--cwd|--profile|--model|--no-save|--diff in /Users/manta/source/repos/manta/squadron/src/squadron/cli/commands/review.py"
  - "grep class AgentConfig|use_default_system_prompt|tools_suppressed_reason|agent_type|setting_sources|permission_mode|^    provider|^    name|^    model|^    cwd|^    instructions|^    credentials|^    allowed_tools|^    api_key|^    base_url in /Users/manta/source/repos/manta/squadron/src/squadron/core/models.py"
  - "grep def get_profile|def profile_credentials|def ensure_provider_loaded|def get_provider|async def create_agent|def create_agent in /Users/manta/source/repos/manta/squadron/src/squadron"
  - "grep NFR|non-functional|load test|tests/load|latency|within .* seconds|106 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture"
  - "grep PullRequest\\(|read_review_state\\(|RecordedCall\\(|reviewers =  in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .github/** in /Users/manta/source/repos/manta/agent-kit"
  - "grep load|CI|one class per file|300 lines|50 lines|docstring|logger.exception|silent in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides/rules/python.md"
  - "grep Cannot send input after starting communication in /Users/manta/.local/share/uv/python"
  - "grep _communication_started = True in /Users/manta/.local/share/uv/python"
  - "grep ^version\\s*=|^name\\s*= in /Users/manta/source/repos/manta/squadron/pyproject.toml"
  - "list_files src/squadron/cli/commands/cwd_resolution.py in /Users/manta/source/repos/manta/squadron"
  - "grep class ProviderProfile|provider:|def get_profile|raise .*Unknown|not found in /Users/manta/source/repos/manta/squadron/src/squadron/providers/profiles.py"
  - "grep LoadedProvider|class AgentProvider|def profile_credentials in /Users/manta/source/repos/manta/squadron/src/squadron"
  - "grep \\[project.scripts\\]|^sq\\s*=|^squadron\\s*=|requires-python|^dependencies in /Users/manta/source/repos/manta/squadron/pyproject.toml"
  - "grep class Message\\b|class Message\\(|sender:|recipients:|message_type:|class MessageType in /Users/manta/source/repos/manta/squadron/src/squadron/core/models.py"
  - "list_files src/squadron/py.typed in /Users/manta/source/repos/manta/squadron"
  - "grep def handle_message|async def shutdown|class Agent\\b|class Agent\\(|class AgentResponse|metadata in /Users/manta/source/repos/manta/squadron/src/squadron/providers/base.py"
  - "grep bypassPermissions|permission_mode in /Users/manta/source/repos/manta/squadron/src/squadron"
  - "grep GH_ENV_OVERRIDES|gh_env|RecordedCall|REAP_TIMEOUT|_kill_and_reap|_communicate|SubprocessCommandRunner\\(|\\.calls\\[|failing_runner|identify_operator|app\\.registered|commands in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\\"sdk\\\"|'sdk'|name=\"sdk\" in /Users/manta/source/repos/manta/squadron/src/squadron/providers/profiles.py"
  - "list_files cpython-3.12*/lib/python3.12/subprocess.py in /Users/manta/.local/share/uv/python"
sectionsInDocument: 46
sectionsCovered: 46
effort: xhigh
turns: 98
promptTokens: 4386052
cachedTokens: 4106575
cacheWriteTokens: 279417
completionTokens: 172986
durationSeconds: 754.5
costUsd: 0.799291
costBasis: provider
squadronVersion: 0.24.38
findings:
  - id: F001
    severity: fail
    category: correctness
    summary: "Task 2 sends stdin through `communicate` in slices, which raises on the second slice"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:52-54"
  - id: F002
    severity: concern
    category: contract
    summary: "`ExpectedCall.error` does not accept `CommandDirectoryError`, which Task 29 needs"
    location: "tests/support/replaying_runner.py:26"
  - id: F003
    severity: concern
    category: sequencing
    summary: "The per-step clone snapshot is compared but never captured"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:424"
  - id: F004
    severity: concern
    category: contract
    summary: "Task 34 has `prepare_round` raise the own-review error; Task 36 and D11 say it is carried"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:428"
  - id: F005
    severity: concern
    category: correctness
    summary: "A clone-snapshot change inside `run_checks` discards the outcomes of earlier checks"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:429"
  - id: F006
    severity: concern
    category: traceability
    summary: "A setup command that changes the tree has no report line, but the success criteria require one"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:427"
  - id: F007
    severity: concern
    category: state
    summary: "Cleanup after a failure before the block yields is not specified"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:259"
  - id: F008
    severity: concern
    category: state
    summary: "End-of-block steps do not say whether steps 3 and 4 run after step 1 or 2 fails"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:285-288"
  - id: F009
    severity: concern
    category: contract
    summary: "`read_review_state`'s new `before_findings` parameter has no stated default, so existing callers break"
    location: "src/review_agent/review_state.py:27"
  - id: F010
    severity: concern
    category: correctness
    summary: "Refusal 2 does not name the login comparison or the deleted-author case"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:136"
  - id: F011
    severity: concern
    category: correctness
    summary: "An existing round record with `rounds: []` makes refusals 6 and 7 index an empty list"
    location: "src/review_agent/round_record/round_record.py:18"
  - id: F012
    severity: concern
    category: contract
    summary: "Task 25's `AgentConfig` values omit three required fields and the awaited `create_agent`"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:316"
  - id: F013
    severity: concern
    category: contract
    summary: "The seam type `LoadedProvider` in the design does not exist in Squadron, and the task does not define it"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:351"
  - id: F014
    severity: concern
    category: correctness
    summary: "The fd-1 redirect does nothing if `child.py` imports Squadron at module top"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:319"
  - id: F015
    severity: concern
    category: test-coverage
    summary: "The `main` test runs in-process, which repoints fd 1 under pytest"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:334"
  - id: F016
    severity: concern
    category: test-coverage
    summary: "The parent-death test's harness must start the child in its own session, or the watchdog kills the test runner"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:336"
  - id: F017
    severity: concern
    category: test-coverage
    summary: "Task 44 introduces a new test that no test task owns, with no defined assertion"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:557"
  - id: F018
    severity: concern
    category: dependencies
    summary: "The load test has no CI gate, and the Python rules require one for this slice"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:29"
  - id: F019
    severity: concern
    category: proportionality
    summary: "44 tasks in one file, 20 of them test-only; one task is overweight"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md"
  - id: F020
    severity: note
    category: traceability
    summary: "End-to-end walkthrough steps 3 to 8 are deferred, so the live round is verified only in pieces"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:564"
  - id: F021
    severity: note
    category: test-coverage
    summary: "The \"recording wrapper\" used by Tasks 22, 35 and 39 is never assigned to a file"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:273"
  - id: F022
    severity: note
    category: sequencing
    summary: "The marker is written before the clone's parent directory is created"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:257"
  - id: F023
    severity: note
    category: traceability
    summary: "The XDG default in Task 13 conflicts with the file's \"no silent fallback values\" rule as written"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:25"
  - id: F024
    severity: note
    category: traceability
    summary: "The worker's instruction text exists only in the task file"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:321"
---

# Review: tasks — slice 101

**Verdict:** FAIL
**Model:** claude-haiku-5-5

## Findings

### [FAIL] Task 2 sends stdin through `communicate` in slices, which raises on the second slice

Line 52 asks for `stdin_text` to be written before stdin closes. Line 54 asks for `child.communicate(timeout=...)` to be called repeatedly in short slices. The obvious implementation is `communicate(input=stdin_bytes, timeout=slice)` inside the loop, and CPython refuses that. In `Popen.communicate`, a non-empty `input` after communication has started raises `ValueError("Cannot send input after starting communication")` (3.13 `subprocess.py:1197-1198`; the same check is in 3.14). The flag is set in a `finally` (3.13 lines 1239-1240), so it is set even when the first slice raises `TimeoutExpired`. Any child that outlives one slice therefore fails on its second call. Every worker call (Tasks 25 and 28) runs for minutes, so the worker path cannot complete. The stdin test in Task 3 passes only because its child exits within one slice. I checked the 3.13 and 3.14 stdlib here; the project's 3.12 was not checked locally. The task must say that `input` goes on the first call only. The code this lands in is `src/review_agent/process/subprocess_runner.py:57-68`.

### [CONCERN] `ExpectedCall.error` does not accept `CommandDirectoryError`, which Task 29 needs

`ExpectedCall.error` is typed `CommandStartError | CommandTimedOutError | None`. Task 2 (line 57) adds only `CommandOutputError`. Task 29 (line 368) needs all four runner errors as `ExpectedCall` errors, including `CommandDirectoryError`. pyproject's pyright `include` covers `tests`, in strict mode, so Task 29 fails the four checks until Task 2 adds the fourth error.

### [CONCERN] The per-step clone snapshot is compared but never captured

D8 (design line 284) requires the clone snapshot to be taken before each worker call and before each command, then compared after. Task 34 (line 424) says "compares the clone snapshot first." Task 36 (line 455) says "compare the clone snapshot before reading the worktree." Neither says where the earlier snapshot is taken or stored. Task 23 takes one snapshot at block start only, and Task 17 defines `clone_snapshot()` without saying when it runs. An implementer has nothing to compare against, so the criterion that a clone change ends the run (design line 449) and the tests for it (Tasks 35 and 37) cannot pass as written. The task should name the capture before each call and the comparison after it.

### [CONCERN] Task 34 has `prepare_round` raise the own-review error; Task 36 and D11 say it is carried

Line 428 says `OwnReviewError` is "one that `prepare_round` raises after recording the outcome." Line 456 says an unexpected exit "sets `failure` to an `OwnReviewError`." D11 (design line 313) requires `prepare_round` to return a `PreparedRound` in every case, with the error in `failure`. Following line 428 literally makes `prepare_round` raise, and that breaks the contract Task 37 tests.

### [CONCERN] A clone-snapshot change inside `run_checks` discards the outcomes of earlier checks

`run_checks` "collects every outcome" (line 429). A clone change "is raised at once" and ends the run (line 424). If check 2 raises, check 1's outcome exists only in a list that `run_checks` never returns. Design line 455 requires the report so far to be printed, with `not reached` after the failure, and D11 requires `PreparedRound` to hold every command outcome. Task 36 does not say that outcomes are appended to the round as each command returns. Add that, and a test in which a clone change at check 2 leaves check 1 in the report.

### [CONCERN] A setup command that changes the tree has no report line, but the success criteria require one

Design line 451 says a setup command, own review or check that changes the tree "ends the run with that step's error ... with a line for it in the report." Design line 419 and Task 38 (line 491) say a failed setup "is raised before the worker and prints no report." Task 34 (line 427) makes `run_setup` raise `SetupFailedError` for both an exit failure and a tree change. The tasks follow line 419, and the criterion at line 451 is not met. The design and the tasks must agree before Task 38 is built.

### [CONCERN] Cleanup after a failure before the block yields is not specified

The end-of-block steps (Task 23, lines 283-288) run only for a yielded block. Several failures come before the yield: a clone or fetch that fails, a head mismatch (line 259), and a failed `git worktree add` (line 281). For each, the tasks do not say what happens to the lock, the marker or a worktree directory. D8 (design line 285) says that when the refresh fails, "only the worktree directory (if any) and the marker are removed." The lock is never mentioned for this path. Without a `try/finally`, the lock stays held in the process. The marker also stays, so the next run deletes the clone, which the design does not intend. Task 22 has no test that checks the marker or the lock after a failed fetch.

### [CONCERN] End-of-block steps do not say whether steps 3 and 4 run after step 1 or 2 fails

Task 23 lists four steps "in this order" and says a removal failure during a raise is logged. It does not say what runs after a failure. If step 2 (worktree directory removal) raises, is the marker removed (step 3) and the lock released (step 4)? D8 (design line 286) says the marker stays only when clone deletion failed. The four steps should run under `finally`, each failure logged, so the lock is always released and the marker goes only when its condition holds. Task 24 has no test for a step-2 failure.

### [CONCERN] `read_review_state`'s new `before_findings` parameter has no stated default, so existing callers break

Task 9 (line 137) says `read_review_state` "gains `before_findings` (that signature, or none)" and that `findings` "passes none." It does not say the parameter defaults to `None`. Three existing calls use three arguments: `src/review_agent/cli.py:85`, `tests/test_review_state.py:33` and `tests/test_review_state.py:66`. A required parameter breaks all three, and Task 9 does not list `tests/test_review_state.py` as updated. Give the parameter a `None` default, and say that the existing callers need no change.

### [CONCERN] Refusal 2 does not name the login comparison or the deleted-author case

`src/review_agent/logins.py:8` is "the one rule for comparing logins": `login_in`, case-insensitive, False for None. Task 9 (line 136) defers refusal 2 to D2 and does not name it. A bare `==` would be a second rule, and it would be case-sensitive. A deleted author has `author_login` None (`host/port/pull_request.py`). That must refuse, and no test in Task 10 covers it.

### [CONCERN] An existing round record with `rounds: []` makes refusals 6 and 7 index an empty list

`RoundRecord.rounds` is `list[Round]` with no minimum length. `parse_round_record` (`src/review_agent/round_record/parse.py:39`) accepts `{"schema_version": 1, "rounds": []}`. Task 9 (line 136) checks "the last round's state," and Task 10 covers "no round record" but not an empty list. Written as `rounds[-1]`, refusal 6 raises `IndexError`, which is not a `ReviewAgentError`, so `report_errors` would let a traceback out. The task should say that zero rounds means refusals 6 and 7 do not hold, and add a case.

### [CONCERN] Task 25's `AgentConfig` values omit three required fields and the awaited `create_agent`

In Squadron 0.24.38, `AgentConfig` (`/Users/manta/source/repos/manta/squadron/src/squadron/core/models.py:59-64`) requires `name`, `agent_type` and `provider`, with no defaults. `composer.py` sets all three. `provider.create_agent(config)` is async (`providers/base.py:129`), and `composer.py:94` awaits it. Line 316 lists the D7 values but not these fields, so the first `AgentConfig(...)` raises a Pydantic validation error. Line 312 says to read Squadron and "correct the names," but it does not say which names. The task should also name the `Message(sender, recipients, content, message_type)` that the stream needs (`core/models.py:159-166`).

### [CONCERN] The seam type `LoadedProvider` in the design does not exist in Squadron, and the task does not define it

API Contracts give `load_provider(profile_name) -> LoadedProvider` (line 351) and `Callable[[str], LoadedProvider]` (line 355). Squadron 0.24.38 has no such name. The nearest are `AgentProvider` (`providers/base.py:116`) and `get_profile` and `get_provider`. Task 25 (line 316) leaves the return type unstated. Task 26's stub needs a concrete type to return. Define it, for example as a small frozen dataclass holding the `ProviderProfile` and the `AgentProvider`.

### [CONCERN] The fd-1 redirect does nothing if `child.py` imports Squadron at module top

Line 319 says `main` points fd 1 at stderr "before importing Squadron." `python -m review_agent.worker.child` runs the module's top-level imports before `main()`. A top-level `from squadron ...` therefore runs before the redirect, and any output Squadron writes at import time reaches stdout and corrupts the JSON response. The task must require every Squadron import to sit inside the functions that use it. `test_worker_imports` (line 337) cannot detect this, because it checks which file imports Squadron, not when.

### [CONCERN] The `main` test runs in-process, which repoints fd 1 under pytest

Line 334 asks for a test that runs `main` with a patched stdin buffer. `main` points fd 1 at stderr and writes its response to the saved descriptor. Run in-process, that replaces pytest's capture of fd 1. `tests/test_cli.py:207-223` already handles this: the `report_errors` broken-pipe test runs in a child process, with the comment "the handler repoints fd 1, which pytest owns here." Task 26 should say the same.

### [CONCERN] The parent-death test's harness must start the child in its own session, or the watchdog kills the test runner

D7 and Task 25 (line 320) make the child kill "its own process group" when its parent dies. Line 336 starts the child from "a parent process" but does not say that the child leads its own group. A child started without `start_new_session=True` shares the test runner's group, so the watchdog's `killpg` kills pytest. The harness must start the child in its own session.

### [CONCERN] Task 44 introduces a new test that no test task owns, with no defined assertion

The read-only guarantee for `gh` (design criterion line 458) first appears in Task 44's checklist, which is a validation step, not a test task. No earlier task has a test for it. The assertion, "the `respond` path makes no `gh` call beyond slice 100's queries," has no defined form: which runner, which call set, which command. Move it into Task 39 or Task 43 with that assertion, following the test-with pattern.

### [CONCERN] The load test has no CI gate, and the Python rules require one for this slice

The Python rules (`project-documents/ai-project-guide/project-guides/rules/python.md:57`) say "CI must gate load tests for slices touching these paths," and the paths there include subprocess, network and concurrency. Slice 101 touches all three. Line 29 defers CI to slice 106, and the architecture places "CI on the public repo (gating the load tests in `tests/load/`)" in 106 (`project-documents/user/architecture/100-slices.review-loop.md:26`). The deferral is documented, but the task file has no CI task. Until 106, Task 3's load test runs only under local pytest. Either add a CI task, even one that runs the four checks, or record the waiver in the design as an accepted gap.

### [CONCERN] 44 tasks in one file, 20 of them test-only; one task is overweight

Twenty tasks are test-only, and several are 1/5 with scope that the preceding implementation task already covers: Tasks 8, 12 and 14. Fold Task 8 into Task 7, Task 12 into Task 11 and Task 14 into Task 13. The test-with pattern still holds, because the test bullets sit inside the implementation task. Task 25 (4/5) mixes Squadron research, the Pydantic models, the child's stream and fd handling, the watchdog and the prompt constant. Split it into (a) research, models, prompt constant and `__init__`, and (b) `child.py`. Task 37 (4/5, ten test bullets) can split happy paths from failure paths if the implementer prefers.

### [NOTE] End-to-end walkthrough steps 3 to 8 are deferred, so the live round is verified only in pieces

The functional criterion for a dry run on an open pull request (design line 443), the live own review (design walkthrough step 6) and a live failing check (step 8) have no live run. Task 44 would still mark the slice complete with "every checkbox checked." The deferral is explicit and its cause is external: no suitable pull request and no remote. Task 27 is the only live run of the worker. Record in `DEVLOG.md` that steps 3 to 8 are open.

### [NOTE] The "recording wrapper" used by Tasks 22, 35 and 39 is never assigned to a file

Task 22 (line 273) introduces it. Task 35 (line 442) and Task 39 (line 504) reuse it. No task creates it, and `tests/support/` holds only the replaying runner. Assign it to a support file in Task 22, and say that it wraps `SubprocessCommandRunner`.

### [NOTE] The marker is written before the clone's parent directory is created

Task 19 (line 242) creates the `clones/` and `worktrees/` parents "when first needed." Task 21 (line 257) writes `{repository}.in-use` before the clone, and the marker sits in `clones/{host}/{owner}/`, which does not exist on a first run. Create the parent first in Task 21, or the first run fails with `FileNotFoundError`.

### [NOTE] The XDG default in Task 13 conflicts with the file's "no silent fallback values" rule as written

Line 25 says "No silent fallback values: a missing value is an error." Task 13 (line 174) falls back to `~/.local/state/review-agent` when `XDG_STATE_HOME` is unset, empty or relative, and Task 14 tests it. The XDG spec mandates that default, so the behaviour is right, but the rule should name the exception.

### [NOTE] The worker's instruction text exists only in the task file

Task 25 says the instructions are "exactly the text below" (lines 321-323). Design D7 (lines 269-273) names the `instructions` value but gives no text. The wording therefore traces to no design decision, and a later design change cannot be checked against it. Move the text into the design, or mark it as provisional wording.

### Run Digest

- Response length: 27910 chars
- Response is newline-free: no
- Tool calls made: 97
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 98
- Tokens — prompt / cached / cache write / completion / reasoning: 4386052 / 4106575 / 279417 / 172986 / not computed
- Duration: 754.5 s
- Cost: $0.80 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 24
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 24
- Finding-shaped matches — surviving validation: 24

### Raw Response

I'll start by mapping the source and test tree, then check each file and claim the task file touches.
The process runner, protocol, replaying runner and errors match what the tasks describe, with one detail to track: `REAP_TIMEOUT_SECONDS` already exists. Next I'll read the config, host and review-state code the tasks change.
`GH_ENV_OVERRIDES` and `gh_env()` live in `host/github.py`, as Task 11 says. Next I'll check the mapping, queries, fixture and the tests that build `PullRequest`.
Two things to track from `test_findings_report.py` and `test_imports.py`. Next I'll check the response and host tests, the support helpers and the fixture the re-recording step depends on.
`test_review_state.py` and `test_github_host.py` line up with Tasks 5, 7 and 8. Next I'll check the config, CLI and process tests the tasks change.
The existing process tests (`test_process.py`, `test_replaying_runner.py`) fit the Task 2 changes. Next I'll check the functions the design says slice 102 and the round code depend on: `unanswered_findings`, `Verdict`, `escape_control_characters` and `select_findings`.
`target.py` accepts `.` and `..` for owner and repository, so Task 4 is needed as written. Next I'll check the findings types the round code will consume, and the verdict and round-state enums.
`select_findings` and `unanswered_findings` exist as the design assumes. Next I'll check the round-record models that the refusals read, the login comparison helper and the trusted-comment flag the prompts will need.
`login_in` is documented as the one login-comparison rule, and Task 9 doesn't name it. I'll check the round-record parser for empty `rounds` (Task 9 reads `rounds[-1]`), and look for a locally installed Squadron to test the task's file references against.
The parser accepts `rounds: []`, so Task 9's `rounds[-1]` has no defined case yet. Next I'll verify the file paths and tooling the task file names: the Python rules, `DEVLOG.md`, the Squadron notes, and the `cf config` command.
The paths and the `cf` command exist. Next I'll read the Squadron interface notes, since Tasks 25 and 34 depend on the facts they record.
The notes say Squadron's source lives at `~/source/repos/manta/squadron`. I'll check whether that checkout exists, so the Squadron names in Tasks 25 and 34 can be verified.
The Squadron source is present and matches the design on `resolve_effective_tools` and the tool-name mapping. Two details differ from what Tasks 25 and 34 say: `composer.py` awaits `create_agent` and sets `agent_type`, `provider`, `name` and `tools_suppressed_reason`. Next I'll check `_exit_on` and the `--diff` range handling that D9 relies on.
`normalize_diff_spec` passes an explicit `a..b` range through unchanged, so D1's `--diff {head}..{change}` works as designed. Next I'll check `AgentConfig`'s fields, since D7 and Task 25 list keyword values that may not exist in the installed model.
Squadron's `AgentConfig` requires `name`, `agent_type` and `provider`, which Task 25's value list omits, and `create_agent` is awaited. Next I'll check the architecture for NFRs and slice 106 (the CI waiver), and look at the `PullRequest(` call sites and `read_review_state` callers that the tasks change.
Slice 106 owns CI and is the one place the architecture says load tests get gated. Next I'll check the Python rules file for its exact load-test and CI wording, and confirm the `PullRequestState` values the refusal code compares against.
The Python rules make CI gating mandatory for slices that touch the subprocess path. Task 2's polling loop raises a related concern: `communicate(input=...)` refuses input once communication has started, and the task doesn't say to pass `stdin_text` only on the first slice. I'll confirm that against the local CPython source before I report it.
Confirmed in CPython: after the first timed-out slice, a second `communicate(input=...)` raises `ValueError`. Next I'll check the local Squadron version against the 0.24.38 pin, and confirm `cwd_resolution.py`, which D9 cites.
The local Squadron checkout is 0.24.38, so the Squadron facts can be checked against the pin. Next I'll check whether the `LoadedProvider` type named in the API Contracts exists in Squadron, and whether `profile_credentials` and `AgentProvider` match.
`LoadedProvider` does not exist in Squadron 0.24.38, and the task file's `load_provider` has no return type. Next I'll check Squadron's console-script names (Task 1 needs `sq`) and its `Message` constructor, which the child must build.
Squadron's `typer` and `pydantic` bounds are compatible with the pins, and `sq` is the console script Task 1 expects. The `child.py` module will be checked under pyright strict, so I'll check whether Squadron ships type information.
Squadron is typed (`py.typed`), so pyright strict will check the Squadron calls. Next I'll check that `bypassPermissions` is a value Squadron's SDK provider accepts, since D7 sets it.
`bypassPermissions` is accepted (the Squadron templates use it), so D7's value holds. Next I'll check the existing smoke test and the remaining tests that could pin `gh_env`, `GH_ENV_OVERRIDES`, `RecordedCall`, `REAP_TIMEOUT_SECONDS` or the command list, since Tasks 2, 11 and 42 change those.
The existing tests confirm two things: `test_cli.py` already runs the fd-1 repointing case in a child process, and `test_github_paging_load.py` shows load tests are a standing convention. Next I'll check that the `sdk` profile D1 names exists by default in Squadron, and that `Message` carries the `metadata` the stream reader uses.
Squadron's `Message` has `metadata`, `sdk` is a valid profile name, and the lookup raises `KeyError` on an unknown profile. Before I settle Task 2's stdin finding, I'll confirm the `_communication_started` flag is set on the timeout path in the stdlib source, and check the 3.12 stdlib the project's `.venv` uses.
## Summary

**Verdict: FAIL.** The task file is well structured, and its success-criteria coverage is good: every functional, technical and integration criterion in the slice design maps to a task. The FAIL is in Task 2. As written, its stdin path breaks every worker call. Beneath it are about 18 concerns: contract gaps against Squadron 0.24.38 and against the existing code, sequencing holes in the cleanup and snapshot steps, and a proportionality issue. The code facts behind these were checked against the repo, the local Squadron 0.24.38 checkout, and the CPython stdlib on this machine.

## Findings

### [FAIL] Task 2 sends stdin through `communicate` in slices, which raises on the second slice
category: correctness
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:52-54

Line 52 asks for `stdin_text` to be written before stdin closes. Line 54 asks for `child.communicate(timeout=...)` to be called repeatedly in short slices. The obvious implementation is `communicate(input=stdin_bytes, timeout=slice)` inside the loop, and CPython refuses that. In `Popen.communicate`, a non-empty `input` after communication has started raises `ValueError("Cannot send input after starting communication")` (3.13 `subprocess.py:1197-1198`; the same check is in 3.14). The flag is set in a `finally` (3.13 lines 1239-1240), so it is set even when the first slice raises `TimeoutExpired`. Any child that outlives one slice therefore fails on its second call. Every worker call (Tasks 25 and 28) runs for minutes, so the worker path cannot complete. The stdin test in Task 3 passes only because its child exits within one slice. I checked the 3.13 and 3.14 stdlib here; the project's 3.12 was not checked locally. The task must say that `input` goes on the first call only. The code this lands in is `src/review_agent/process/subprocess_runner.py:57-68`.

### [CONCERN] `ExpectedCall.error` does not accept `CommandDirectoryError`, which Task 29 needs
category: contract
location: tests/support/replaying_runner.py:26

`ExpectedCall.error` is typed `CommandStartError | CommandTimedOutError | None`. Task 2 (line 57) adds only `CommandOutputError`. Task 29 (line 368) needs all four runner errors as `ExpectedCall` errors, including `CommandDirectoryError`. pyproject's pyright `include` covers `tests`, in strict mode, so Task 29 fails the four checks until Task 2 adds the fourth error.

### [CONCERN] The per-step clone snapshot is compared but never captured
category: sequencing
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:424

D8 (design line 284) requires the clone snapshot to be taken before each worker call and before each command, then compared after. Task 34 (line 424) says "compares the clone snapshot first." Task 36 (line 455) says "compare the clone snapshot before reading the worktree." Neither says where the earlier snapshot is taken or stored. Task 23 takes one snapshot at block start only, and Task 17 defines `clone_snapshot()` without saying when it runs. An implementer has nothing to compare against, so the criterion that a clone change ends the run (design line 449) and the tests for it (Tasks 35 and 37) cannot pass as written. The task should name the capture before each call and the comparison after it.

### [CONCERN] Task 34 has `prepare_round` raise the own-review error; Task 36 and D11 say it is carried
category: contract
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:428

Line 428 says `OwnReviewError` is "one that `prepare_round` raises after recording the outcome." Line 456 says an unexpected exit "sets `failure` to an `OwnReviewError`." D11 (design line 313) requires `prepare_round` to return a `PreparedRound` in every case, with the error in `failure`. Following line 428 literally makes `prepare_round` raise, and that breaks the contract Task 37 tests.

### [CONCERN] A clone-snapshot change inside `run_checks` discards the outcomes of earlier checks
category: correctness
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:429

`run_checks` "collects every outcome" (line 429). A clone change "is raised at once" and ends the run (line 424). If check 2 raises, check 1's outcome exists only in a list that `run_checks` never returns. Design line 455 requires the report so far to be printed, with `not reached` after the failure, and D11 requires `PreparedRound` to hold every command outcome. Task 36 does not say that outcomes are appended to the round as each command returns. Add that, and a test in which a clone change at check 2 leaves check 1 in the report.

### [CONCERN] A setup command that changes the tree has no report line, but the success criteria require one
category: traceability
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:427

Design line 451 says a setup command, own review or check that changes the tree "ends the run with that step's error ... with a line for it in the report." Design line 419 and Task 38 (line 491) say a failed setup "is raised before the worker and prints no report." Task 34 (line 427) makes `run_setup` raise `SetupFailedError` for both an exit failure and a tree change. The tasks follow line 419, and the criterion at line 451 is not met. The design and the tasks must agree before Task 38 is built.

### [CONCERN] Cleanup after a failure before the block yields is not specified
category: state
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:259

The end-of-block steps (Task 23, lines 283-288) run only for a yielded block. Several failures come before the yield: a clone or fetch that fails, a head mismatch (line 259), and a failed `git worktree add` (line 281). For each, the tasks do not say what happens to the lock, the marker or a worktree directory. D8 (design line 285) says that when the refresh fails, "only the worktree directory (if any) and the marker are removed." The lock is never mentioned for this path. Without a `try/finally`, the lock stays held in the process. The marker also stays, so the next run deletes the clone, which the design does not intend. Task 22 has no test that checks the marker or the lock after a failed fetch.

### [CONCERN] End-of-block steps do not say whether steps 3 and 4 run after step 1 or 2 fails
category: state
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:285-288

Task 23 lists four steps "in this order" and says a removal failure during a raise is logged. It does not say what runs after a failure. If step 2 (worktree directory removal) raises, is the marker removed (step 3) and the lock released (step 4)? D8 (design line 286) says the marker stays only when clone deletion failed. The four steps should run under `finally`, each failure logged, so the lock is always released and the marker goes only when its condition holds. Task 24 has no test for a step-2 failure.

### [CONCERN] `read_review_state`'s new `before_findings` parameter has no stated default, so existing callers break
category: contract
location: src/review_agent/review_state.py:27

Task 9 (line 137) says `read_review_state` "gains `before_findings` (that signature, or none)" and that `findings` "passes none." It does not say the parameter defaults to `None`. Three existing calls use three arguments: `src/review_agent/cli.py:85`, `tests/test_review_state.py:33` and `tests/test_review_state.py:66`. A required parameter breaks all three, and Task 9 does not list `tests/test_review_state.py` as updated. Give the parameter a `None` default, and say that the existing callers need no change.

### [CONCERN] Refusal 2 does not name the login comparison or the deleted-author case
category: correctness
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:136

`src/review_agent/logins.py:8` is "the one rule for comparing logins": `login_in`, case-insensitive, False for None. Task 9 (line 136) defers refusal 2 to D2 and does not name it. A bare `==` would be a second rule, and it would be case-sensitive. A deleted author has `author_login` None (`host/port/pull_request.py`). That must refuse, and no test in Task 10 covers it.

### [CONCERN] An existing round record with `rounds: []` makes refusals 6 and 7 index an empty list
category: correctness
location: src/review_agent/round_record/round_record.py:18

`RoundRecord.rounds` is `list[Round]` with no minimum length. `parse_round_record` (`src/review_agent/round_record/parse.py:39`) accepts `{"schema_version": 1, "rounds": []}`. Task 9 (line 136) checks "the last round's state," and Task 10 covers "no round record" but not an empty list. Written as `rounds[-1]`, refusal 6 raises `IndexError`, which is not a `ReviewAgentError`, so `report_errors` would let a traceback out. The task should say that zero rounds means refusals 6 and 7 do not hold, and add a case.

### [CONCERN] Task 25's `AgentConfig` values omit three required fields and the awaited `create_agent`
category: contract
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:316

In Squadron 0.24.38, `AgentConfig` (`/Users/manta/source/repos/manta/squadron/src/squadron/core/models.py:59-64`) requires `name`, `agent_type` and `provider`, with no defaults. `composer.py` sets all three. `provider.create_agent(config)` is async (`providers/base.py:129`), and `composer.py:94` awaits it. Line 316 lists the D7 values but not these fields, so the first `AgentConfig(...)` raises a Pydantic validation error. Line 312 says to read Squadron and "correct the names," but it does not say which names. The task should also name the `Message(sender, recipients, content, message_type)` that the stream needs (`core/models.py:159-166`).

### [CONCERN] The seam type `LoadedProvider` in the design does not exist in Squadron, and the task does not define it
category: contract
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:351

API Contracts give `load_provider(profile_name) -> LoadedProvider` (line 351) and `Callable[[str], LoadedProvider]` (line 355). Squadron 0.24.38 has no such name. The nearest are `AgentProvider` (`providers/base.py:116`) and `get_profile` and `get_provider`. Task 25 (line 316) leaves the return type unstated. Task 26's stub needs a concrete type to return. Define it, for example as a small frozen dataclass holding the `ProviderProfile` and the `AgentProvider`.

### [CONCERN] The fd-1 redirect does nothing if `child.py` imports Squadron at module top
category: correctness
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:319

Line 319 says `main` points fd 1 at stderr "before importing Squadron." `python -m review_agent.worker.child` runs the module's top-level imports before `main()`. A top-level `from squadron ...` therefore runs before the redirect, and any output Squadron writes at import time reaches stdout and corrupts the JSON response. The task must require every Squadron import to sit inside the functions that use it. `test_worker_imports` (line 337) cannot detect this, because it checks which file imports Squadron, not when.

### [CONCERN] The `main` test runs in-process, which repoints fd 1 under pytest
category: test-coverage
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:334

Line 334 asks for a test that runs `main` with a patched stdin buffer. `main` points fd 1 at stderr and writes its response to the saved descriptor. Run in-process, that replaces pytest's capture of fd 1. `tests/test_cli.py:207-223` already handles this: the `report_errors` broken-pipe test runs in a child process, with the comment "the handler repoints fd 1, which pytest owns here." Task 26 should say the same.

### [CONCERN] The parent-death test's harness must start the child in its own session, or the watchdog kills the test runner
category: test-coverage
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:336

D7 and Task 25 (line 320) make the child kill "its own process group" when its parent dies. Line 336 starts the child from "a parent process" but does not say that the child leads its own group. A child started without `start_new_session=True` shares the test runner's group, so the watchdog's `killpg` kills pytest. The harness must start the child in its own session.

### [CONCERN] Task 44 introduces a new test that no test task owns, with no defined assertion
category: test-coverage
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:557

The read-only guarantee for `gh` (design criterion line 458) first appears in Task 44's checklist, which is a validation step, not a test task. No earlier task has a test for it. The assertion, "the `respond` path makes no `gh` call beyond slice 100's queries," has no defined form: which runner, which call set, which command. Move it into Task 39 or Task 43 with that assertion, following the test-with pattern.

### [CONCERN] The load test has no CI gate, and the Python rules require one for this slice
category: dependencies
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:29

The Python rules (`project-documents/ai-project-guide/project-guides/rules/python.md:57`) say "CI must gate load tests for slices touching these paths," and the paths there include subprocess, network and concurrency. Slice 101 touches all three. Line 29 defers CI to slice 106, and the architecture places "CI on the public repo (gating the load tests in `tests/load/`)" in 106 (`project-documents/user/architecture/100-slices.review-loop.md:26`). The deferral is documented, but the task file has no CI task. Until 106, Task 3's load test runs only under local pytest. Either add a CI task, even one that runs the four checks, or record the waiver in the design as an accepted gap.

### [CONCERN] 44 tasks in one file, 20 of them test-only; one task is overweight
category: proportionality
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md

Twenty tasks are test-only, and several are 1/5 with scope that the preceding implementation task already covers: Tasks 8, 12 and 14. Fold Task 8 into Task 7, Task 12 into Task 11 and Task 14 into Task 13. The test-with pattern still holds, because the test bullets sit inside the implementation task. Task 25 (4/5) mixes Squadron research, the Pydantic models, the child's stream and fd handling, the watchdog and the prompt constant. Split it into (a) research, models, prompt constant and `__init__`, and (b) `child.py`. Task 37 (4/5, ten test bullets) can split happy paths from failure paths if the implementer prefers.

### [NOTE] End-to-end walkthrough steps 3 to 8 are deferred, so the live round is verified only in pieces
category: traceability
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:564

The functional criterion for a dry run on an open pull request (design line 443), the live own review (design walkthrough step 6) and a live failing check (step 8) have no live run. Task 44 would still mark the slice complete with "every checkbox checked." The deferral is explicit and its cause is external: no suitable pull request and no remote. Task 27 is the only live run of the worker. Record in `DEVLOG.md` that steps 3 to 8 are open.

### [NOTE] The "recording wrapper" used by Tasks 22, 35 and 39 is never assigned to a file
category: test-coverage
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:273

Task 22 (line 273) introduces it. Task 35 (line 442) and Task 39 (line 504) reuse it. No task creates it, and `tests/support/` holds only the replaying runner. Assign it to a support file in Task 22, and say that it wraps `SubprocessCommandRunner`.

### [NOTE] The marker is written before the clone's parent directory is created
category: sequencing
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:257

Task 19 (line 242) creates the `clones/` and `worktrees/` parents "when first needed." Task 21 (line 257) writes `{repository}.in-use` before the clone, and the marker sits in `clones/{host}/{owner}/`, which does not exist on a first run. Create the parent first in Task 21, or the first run fails with `FileNotFoundError`.

### [NOTE] The XDG default in Task 13 conflicts with the file's "no silent fallback values" rule as written
category: traceability
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:25

Line 25 says "No silent fallback values: a missing value is an error." Task 13 (line 174) falls back to `~/.local/state/review-agent` when `XDG_STATE_HOME` is unset, empty or relative, and Task 14 tests it. The XDG spec mandates that default, so the behaviour is right, but the rule should name the exception.

### [NOTE] The worker's instruction text exists only in the task file
category: traceability
location: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:321

Task 25 says the instructions are "exactly the text below" (lines 321-323). Design D7 (lines 269-273) names the `instructions` value but gives no text. The wording therefore traces to no design decision, and a later design change cannot be checked against it. Move the text into the design, or mark it as provisional wording.

## Coverage

- Context Summary: checked the slice pointer, rules paths, prerequisites, the `cf` command and the CI waiver against the repo.
- Tasks: checked sequencing, test-with pattern, commit markers and proportionality across 44 tasks.
- Task 1: Branch, dependency and error types: pyproject pins, `sq` script in Squadron 0.24.38, error classes absent from `errors.py`.
- Task 2: CommandRunner working directory, stdin and group kill: checked against `subprocess_runner.py`, `command_runner.py` and the replaying runner. FAIL on stdin, plus the `ExpectedCall` union.
- Task 3: CommandRunner tests: checked against existing `test_process.py` and the load test; reap and interrupt tests present.
- Task 4: URL parser refuses `.` and `..`: confirmed the regex accepts both, so the task is needed.
- Task 5: Configuration keys: checked `repository_config.py`, `load.py` and every test that writes a section.
- Task 6: Tests for the configuration keys: mapped each D1 rule to a case.
- Task 7: Pull-request fields: checked `PullRequest`, `PullRequestNode`, the query and the positional call in `test_findings_report.py`.
- Task 8: Tests for the pull-request fields: test files exist; test-only, can fold into Task 7.
- Task 9: Refusals: checked `review_state.py`, `logins.py` and the empty-rounds case; before_findings default and login rule raised.
- Task 10: Tests for refusals: hook order covered; empty rounds list and deleted author not covered.
- Task 11: Isolated environment: `GH_ENV_OVERRIDES` is at `host/github.py:41`, as stated.
- Task 12: Tests for the isolated environment: matches D4's key list.
- Task 13: State directory and git arguments: XDG default conflicts with the stated rule.
- Task 14: Tests for state directory and git arguments: test-only, can fold into Task 13.
- Task 15: Clone snapshot: matches D8's contents; reads files before git parts as D8 requires.
- Task 16: Tests for the clone snapshot: covers each named difference and the missing `hooks` case.
- Task 17: Worktree: checked the runner errors and UTF-8 mapping; errors are converted to `WorkspaceError`.
- Task 18: Tests for the worktree: covers the UTF-8 change, the identity-free commit and `read_change`.
- Task 19: Workspace lock, directories and git version: flock order correct; parent-directory ordering noted.
- Task 20: Tests for lock, directories and version: covers the held lock, the old git and the unwritable state directory.
- Task 21: Workspace clone and refresh: marker ordering correct; pre-yield failure cleanup missing; parent directory noted.
- Task 22: Tests for clone and refresh: covers marker and failed fetch; recording wrapper unassigned.
- Task 23: Workspace worktree, marker and exit comparison: step order matches D8; failure handling of steps 2 to 4 unspecified.
- Task 24: Tests for worktree lifecycle: covers each difference, the unreadable snapshot, the worker deleting the worktree and the removal failure.
- Task 25: Worker child: checked against Squadron 0.24.38; AgentConfig fields, `LoadedProvider`, import ordering and the instruction text raised.
- Task 26: Tests for the worker child: in-process `main` and the harness session raised.
- Task 27: Run the child by hand: sequenced after the child and the isolated environment; fixture path consistent.
- Task 28: Worker protocol and ProcessWorker: matches D7 and the runner errors.
- Task 29: Tests for ProcessWorker: `CommandDirectoryError` not accepted by `ExpectedCall`.
- Task 30: The worker's answer: models and validation match D6.
- Task 31: Tests for the answer: covers each D6 way of finding the document and each reason.
- Task 32: Prompts: covers the four builders, the output cut and the earlier-edits sentence.
- Task 33: Tests for prompts: covers untrusted-comment exclusion, cut output and the thread-id rule.
- Task 34: Round commands: per-step snapshot capture missing; `raise` versus `failure` contradiction; setup report line; lost outcomes.
- Task 35: Tests for round commands: relies on the unassigned recording wrapper.
- Task 36: prepare_round: per-step snapshot comparison without capture; outcome loss on raise.
- Task 37: Tests for prepare_round: covers each failure path and the call counts; ten bullets, large.
- Task 38: run_dry_round: setup raise and step order consistent with D11.
- Task 39: Tests for run_dry_round: covers the refusal, nothing-to-answer, setup failure, interrupt and the no-push check.
- Task 40: Report: layout follows the design; line forms and escaping covered.
- Task 41: Tests for the report: covers each line form, `not reached` and the ESC character.
- Task 42: The respond command: logger and handler levels match `cli.py:52`; `--dry-run` gate in place.
- Task 43: Tests for the respond command: Typer paths and the monkeypatched round covered.
- Task 44: Final validation and walkthrough: unassigned read-only test; walkthrough steps 3 to 8 deferred.
