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
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/tasks/101-tasks.judge-and-fix-dry.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261125
dateUpdated: 20261125
reviewedSha: fd60bc2cbaac8b60f09e30e70a63950c09513259
reviewedBlob: 957a5bf21364e5f5f5859e27fe45f045778d9a10
reviewedBlobCurrent: true
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 56
injected:
  - key: input
    path: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md"
    chars: 54734
    sha256: 283e680ad848f84393eef818fb13cfd77f933039ee7f209fda2d45dd96417b0e
    whole: true
  - key: against
    path: "project-documents/user/slices/101-slice.judge-and-fix-dry.md"
    chars: 58262
    sha256: aec64e5e41b4b02babe3be865e24e4f4b82991e2e09a7ca263ff6f0cc4931013
    whole: true
filesRead:
  - "pyproject.toml"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/process/command_runner.py"
  - "src/review_agent/errors.py"
  - "tests/support/replaying_runner.py"
  - "src/review_agent/process/__init__.py"
  - "tests/test_process.py"
  - "tests/load/test_subprocess_output_load.py"
  - "tests/test_replaying_runner.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/target.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/github_responses/pull_request_node.py"
  - "src/review_agent/host/github_mapping.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/logins.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/findings/finding.py"
  - "src/review_agent/findings/select.py"
  - "tests/test_config.py"
  - "tests/test_imports.py"
  - "src/review_agent/findings/finding_comment.py"
  - "tests/test_findings_report.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "tests/test_github_queries.py"
  - "src/review_agent/host/github.py"
  - "tests/test_cli.py"
  - "tests/test_review_state.py"
  - "src/review_agent/__init__.py"
  - "tests/test_cli_smoke.py"
searches:
  - "list_files src/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files **/.github/** in ."
  - "list_files **/DEVLOG.md in ."
  - "grep def run\\(|CommandRunner|communicate|Popen|_kill_and_reap|_communicate in /Users/manta/source/repos/manta/agent-kit"
  - "grep GH_ENV_OVERRIDES|def login_in|class Verdict|class RoundState|class RoundRecordLookup|class RoundRecord\\b|class Round\\b|STARTED|started|def escape_control_characters|class Operator|class Finding\\b|trusted|def unanswered_findings|class FindingSelection|class FindingComment|CommandStartError|CommandTim\u2026 in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep GH_ENV_OVERRIDES|reviewers =|RepositoryConfig\\(|PullRequest\\(|CONFIG =|VALID =|read_review_state\\(|read_pull_request|MODULES in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/fixtures/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep headRefOid|headRefName|PULL_REQUEST_QUERY|pull-request.json in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files **/squadron/pr/composer.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review_agent/config/path.py in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files uv.lock in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/project-guides/rules/python.md in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/notes/100-squadron-interfaces.review-agent.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep integration_branch in /Users/manta/source/repos/manta/agent-kit"
  - "grep GH_ENV|gh_env|os\\.environ|XDG_STATE|state_dir|flock|in-use in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep reviewers|repositories\\.|\\[repositories in /Users/manta/source/repos/manta/agent-kit"
sectionsInDocument: 46
sectionsCovered: 46
effort: xhigh
turns: 57
promptTokens: 2043415
cachedTokens: 1842745
cacheWriteTokens: 200638
completionTokens: 156070
durationSeconds: 666.7
costUsd: 0.533587
costBasis: provider
squadronVersion: 0.24.38
findings:
  - id: F001
    severity: concern
    category: error-handling
    summary: "Runner's normal-exit collection has no timeout path"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:54-56"
  - id: F002
    severity: concern
    category: ambiguity
    summary: "The snapshot's detached flag has no method, and the obvious one fails"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:194-195"
  - id: F003
    severity: concern
    category: sequencing
    summary: "End-of-run order is ambiguous about creation and removal"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:282-283"
  - id: F004
    severity: concern
    category: sequencing
    summary: "A read-only directory leaves a state no later run can clear"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:258, 282, 286-287"
  - id: F005
    severity: concern
    category: ambiguity
    summary: "The \"otherwise\" in prepare_round's own-review branch is ambiguous"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:465"
  - id: F006
    severity: concern
    category: coverage
    summary: "No test has prepare_round carry a WorkspaceError"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:476-487"
  - id: F007
    severity: concern
    category: sequencing
    summary: "The recording wrapper has no shared file and three users"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:273-274"
  - id: F008
    severity: concern
    category: ci
    summary: "The load test has no CI gate, and CI is waived to a slice outside this breakdown"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:29"
  - id: F009
    severity: concern
    category: coverage
    summary: "Criteria that need a live pull request are not verified, and the slice can close without them"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:572-575"
  - id: F010
    severity: concern
    category: code-fit
    summary: "Squadron's types under strict pyright are not addressed"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:311-332"
  - id: F011
    severity: concern
    category: proportionality
    summary: "Task 25 is too large for one pass"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:311-332"
  - id: F012
    severity: concern
    category: proportionality
    summary: "Task 36 is too large for one pass"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:456-470"
  - id: F013
    severity: concern
    category: proportionality
    summary: "The file restates the design and is longer than it needs to be"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md"
  - id: F014
    severity: concern
    category: security
    summary: "The worktree's `.git` file and its administrative directory are outside the snapshot"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:194, 217"
  - id: F015
    severity: note
    category: code-fit
    summary: "REAP_TIMEOUT_SECONDS already exists"
    location: "src/review_agent/process/subprocess_runner.py:22"
  - id: F016
    severity: note
    category: coverage
    summary: "GIT_LOCAL_TIMEOUT_SECONDS has no consumer"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:176"
  - id: F017
    severity: note
    category: ambiguity
    summary: "Task 7 names no files and no fixture method"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:116-119"
  - id: F018
    severity: note
    category: scope
    summary: "Task 25's worker instructions are a decision made only in the task file"
    location: "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:328-330"
  - id: F019
    severity: pass
    category: uncategorized
    summary: "Task 5's named test fixtures exist, and no other writer of a configuration section exists"
    location: "tests/test_findings_report.py:53-63"
  - id: F020
    severity: pass
    category: uncategorized
    summary: "The read_review_state insertion point matches Task 9"
    location: "src/review_agent/review_state.py:40-43"
  - id: F021
    severity: pass
    category: uncategorized
    summary: "The GH_ENV_OVERRIDES move and the URL-parser fix are as described"
    location: "src/review_agent/target.py:12-13"
---

# Review: tasks — slice 101

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] Runner's normal-exit collection has no timeout path

Task 2 says that after a normal exit the group is killed and the rest of the output is collected with `communicate(timeout=REAP_TIMEOUT_SECONDS)`. The design's D10 (lines 305 and 307) says a process that left the group, such as one started with `setsid`, is not reached. Such a process keeps the pipes open, so this second `communicate` raises `TimeoutExpired`, and no step says what to do with it. The existing `_kill_and_reap` handles the same expiry by closing the streams (`src/review_agent/process/subprocess_runner.py:78-84`). `TimeoutExpired` is not a `ReviewAgentError`, and `report_errors` (`src/review_agent/cli.py:58-73`) does not catch it, so the user would see a traceback. Task 3 (line 67) tests only processes that stay in the group.

### [CONCERN] The snapshot's detached flag has no method, and the obvious one fails

Task 15 requires a "detached flag" in `CloneSnapshot` and says any failing git call is a `WorkspaceError`. Every worktree is detached (line 282). `git symbolic-ref -q HEAD` exits non-zero on a detached HEAD, so the natural implementation raises on every snapshot, and Task 16's detached-head case (line 202) fails for the wrong reason. Name a command that exits 0 in both states, such as `git rev-parse --symbolic-full-name HEAD`, and have the test pin it.

### [CONCERN] End-of-run order is ambiguous about creation and removal

Line 283 says "take the snapshot after the refresh", which a reader can place before `git worktree add` (line 282). The snapshot reads the worktree's `HEAD`, which does not exist until the add runs, so every run would fail there. The leftover removal is listed after the add, but `git worktree add` refuses a non-empty directory at the path, so the removal must come first. State the order explicitly: prune, remove leftover, add, snapshot, yield.

### [CONCERN] A read-only directory leaves a state no later run can clear

The worker has a shell and can make a directory in the clone or the worktree read-only. A plain removal then fails: the clone deletion in Task 21, step 1 of Task 23, or the worktree deletion in step 2. When the clone deletion fails, the marker stays (line 287). The next run then fails at the same deletion, and nothing in the plan restores write permission or retries, so only a person deleting files ends the state. Add a step that makes the tree writable before removal, or a removal that adds owner write permission on error, and a case for it in Task 24.

### [CONCERN] The "otherwise" in prepare_round's own-review branch is ambiguous

Line 465 reads "When the worktree changed and an own review is configured: ...; otherwise call the worker with its output." Read literally, a repository with no own review, or a worktree that did not change, calls the worker with no output. The design's Data Flow step 5.2 (design line 133) calls the worker only when both conditions hold. The extra call would also break Task 37's "1 call" case (line 477).

### [CONCERN] No test has prepare_round carry a WorkspaceError

The Technical Requirements (design line 471) require every failure `prepare_round` carries to be tested, each with its worker call count. Task 37's cases cover `WorkerError`, `OwnReviewError` and `ChecksFailedError` only. A `WorkspaceError` from `read_change` on a non-UTF-8 tracked file (design line 462 names this case) or from `tree_id` is never tested, and nothing tests the path that carries it into the report. Task 41 tests only the printed form.

### [CONCERN] The recording wrapper has no shared file and three users

Task 22 creates a "recording runner wrapper" without naming a file. Task 35 (line 450) needs one, and Task 39 (line 514) refers to "Task 22's recording wrapper". Name a file under `tests/support/` in Task 22, so Tasks 35 and 39 import it rather than copying it or importing from another test module.

### [CONCERN] The load test has no CI gate, and CI is waived to a slice outside this breakdown

Task 3 adds a timed load case (line 70). Line 29 waives CI until slice 106, which is not in this breakdown. The repository has no `.github/` directory, though a `setup-ci` skill exists under `.agents/skills/`. Without a CI wiring task, the load case is gated only by a developer running `uv run pytest`. Add a CI wiring task, or record the waiver as a named gap in the slice's status.

### [CONCERN] Criteria that need a live pull request are not verified, and the slice can close without them

Functional criterion 1 (a dry run on an open pull request, design line 450) and the real-repository walkthrough steps (design lines 512-537) can be tested only with the replayed host and the scripted worker. Task 44 closes the slice when "every checkbox above is checked" (line 573), and line 575 places walkthrough steps 3-8 outside the tasks. Creating a pull request is outward-facing, so deferring it is reasonable. But the plan should then name the unverified criteria in the slice's record, and keep the slice open until one exists, rather than let the checkboxes close it.

### [CONCERN] Squadron's types under strict pyright are not addressed

Unverified: `squadron-ai` is not installed here. `pyproject.toml:42` sets `typeCheckingMode = "strict"`. If Squadron ships no type information, its uses in `child.py` (`ProviderProfile`, `AgentProvider`, `AgentConfig`) may produce unknown-type errors, and the four checks fail. Task 25 says nothing about typing those calls. Add a step that checks for `py.typed` at 0.24.38 and, if it is absent, says how the calls are typed, such as a narrow wrapper with a reason.

### [CONCERN] Task 25 is too large for one pass

Task 25 (effort 4/5) combines the Squadron fact check and its DEVLOG notes, the package `__init__`, two Pydantic models, the prompt constant, `LoadedProvider`, `load_provider`, `run_agent`, `main`, and the watchdog, about fourteen bullets. Split it: (a) the models, `__init__.py`, the prompt constant and the fact check; (b) `child.py`. Task 26 already tests (b) on its own.

### [CONCERN] Task 36 is too large for one pass

Task 36 (effort 4/5) is the whole round state machine: worker call, retry, snapshot compares, own review, checks with retry, validation and the change read. Split it at the own-review step: (a) the worker calls and the first answer with its retry; (b) the own review, checks and validation, each taking the outcome list. Task 37's eleven cases then map onto the two parts.

### [CONCERN] The file restates the design and is longer than it needs to be

The task file runs 577 lines against the design's 569. Most task bodies repeat design decisions nearly word for word: Tasks 19-24 repeat D3 and D8, and Task 23 repeats the D8 end-of-run sequence. Keep the steps, and point to the design section for the rationale. Merge Task 8 into Task 7 and Task 14 into Task 13, since each is a single test task of one or two bullets; the test-with pattern still holds.

### [CONCERN] The worktree's `.git` file and its administrative directory are outside the snapshot

The design's D8 (line 285) excludes the worktree's administrative directory from the snapshot. Git in a worktree finds its directory through the worktree's `.git` file, and then reads the repository config through the directory's `commondir`. The worker can rewrite either. A config it writes could then supply a `filter.*.clean` that `tree_id()` runs on the next `git add`, which is the case design line 141 says the snapshot exists to stop. Either compare the `.git` file and the `commondir` and `gitdir` files too, or pass `GIT_DIR` and `GIT_COMMON_DIR` on every worktree git call so the `.git` file is not followed.

### [NOTE] REAP_TIMEOUT_SECONDS already exists

Task 2 (line 56) says the final wait gets `REAP_TIMEOUT_SECONDS` "(one constant)". The constant exists at line 22 and is already used at line 77. The unbounded call is `child.wait()` at line 84. Say "reuse the existing constant" so the implementer does not add a second one.

### [NOTE] GIT_LOCAL_TIMEOUT_SECONDS has no consumer

Task 13 defines the constant. No task names a local git call that uses it, and Tasks 15, 17, 19 and 23 give no timeouts. Name the calls, or drop the constant.

### [NOTE] Task 7 names no files and no fixture method

The query is `PULL_REQUEST_QUERY` in `src/review_agent/host/github_queries.py:7-14`. `to_pull_request` is in `src/review_agent/host/github_mapping.py:27-37`, and `PullRequestNode` is in `src/review_agent/host/github_responses/pull_request_node.py`. `RepositoryPermission` also has to be exported from `host/port/__init__.py`, which the task does not mention. The fixture is to be recorded "the way slice 100 recorded its fixtures", but the plan does not say how that was done.

### [NOTE] Task 25's worker instructions are a decision made only in the task file

The exact instructions text (line 330) is not in the design. D5 and D7 describe what the prompts and the agent carry, but not the wording. Either move the text into the design, or mark it as a choice the implementer may change. No success criterion depends on the wording.

### [PASS] Task 5's named test fixtures exist, and no other writer of a configuration section exists

Verified: `tests/test_config.py:9` (VALID), `tests/test_cli.py:39` (CONFIG), `tests/test_review_state.py:19` (CONFIG), and `tests/test_findings_report.py:53-63` (a positional `PullRequest(...)` and `RepositoryConfig(reviewers=...)`). A search for `reviewers`, `repositories.` and `[repositories` in Python files finds no other writer. The existing `ERROR_CASES` in `tests/test_config.py:70-111` still pass once the required keys exist, since each asserts a substring. Task 5 does not need to change them.

### [PASS] The read_review_state insertion point matches Task 9

The comments and the round-record lookup run at line 40, before the threads at line 41. A `before_findings=None` default leaves `cli.py:85` and the existing tests unchanged.

### [PASS] The GH_ENV_OVERRIDES move and the URL-parser fix are as described

`GH_ENV_OVERRIDES` is defined at `src/review_agent/host/github.py:41`, used only at line 137, and imported by no test, so Task 11 is safe. The `target.py` regex accepts `.` and `..` for owner and repository, so Task 4 is needed.

### Run Digest

- Response length: 21324 chars
- Response is newline-free: no
- Tool calls made: 56
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 57
- Tokens — prompt / cached / cache write / completion / reasoning: 2043415 / 1842745 / 200638 / 156070 / not computed
- Duration: 666.7 s
- Cost: $0.53 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 21
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 21
- Finding-shaped matches — surviving validation: 21
