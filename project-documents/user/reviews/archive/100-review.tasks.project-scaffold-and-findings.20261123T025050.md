---
docType: review
layer: project
reviewType: tasks
slice: project-scaffold-and-findings
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: FAIL
verdictSource: stated
sourceDocument: project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261122
dateUpdated: 20261122
reviewedSha: c23d28be273db9ab9b7c48555410fed70ae710b4
reviewedBlob: 9ef6b1267bfb73f77a2b7e0c389f20bf529eea99
reviewedBlobCurrent: false
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 17
injected:
  - key: input
    path: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md"
    chars: 30766
    sha256: 626524ed7c3387033da78743ab21a85cf5c16e74e5c66b9648dcfc3778c0105e
    whole: true
  - key: against
    path: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
    chars: 47421
    sha256: ca39bcaa06e6186d83c8571245a3f1e923a52ce6222744d809dc36e65e58fe29
    whole: true
filesRead:
  - ".gitignore"
  - "project-documents/ai-project-guide/project-guides/lint/python/ruff.toml"
  - "project-documents/ai-project-guide/project-guides/rules/python.md"
  - "CLAUDE.md"
  - "project-documents/ai-project-guide/project-guides/rules/testing.md"
  - "project-documents/ai-project-guide/project-guides/rules/git.md"
  - "project-documents/ai-project-guide/project-guides/guide.ai-project.005-task-breakdown.md"
  - "project-documents/ai-project-guide/file-naming-conventions.md"
  - "project-documents/ai-project-guide/project-guides/ci/python/ci.yml"
searches:
  - "list_files **/*.py in ."
  - "list_files {pyproject.toml,CLAUDE.md,.gitignore,LICENSE,uv.lock,src/**,tests/**} in ."
  - "list_files project-documents/ai-project-guide/project-guides/rules/*.md in ."
  - "list_files project-documents/ai-project-guide/**/*{file-naming,task,tasks}*.md in ."
  - "grep Judge and fix in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture"
  - "grep integration_branch in /Users/manta/source/repos/manta/agent-kit"
  - "grep 101[^|]{0,80} in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep integration_branch in /Users/manta/source/repos/manta/agent-kit/.context-forge.local.toml"
sectionsInDocument: 25
sectionsCovered: 25
effort: xhigh
turns: 18
promptTokens: 642546
cachedTokens: 475096
cacheWriteTokens: 167438
completionTokens: 129036
durationSeconds: 550.3
costUsd: 0.361082
costBasis: provider
runId: run-20261123-p456-7b005091
squadronVersion: 0.24.37
findings:
  - id: F001
    severity: fail
    category: rules
    summary: "Load test has no CI gate"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:261"
  - id: F002
    severity: fail
    category: requirements
    summary: "Task 13's comparison contradicts the threads query"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:220"
  - id: F003
    severity: fail
    category: sequencing
    summary: "Task 22's full-output test cannot replay the recorded threads"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:341"
  - id: F004
    severity: concern
    category: ambiguity
    summary: "Top-level handler placement is unspecified"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:335"
  - id: F005
    severity: concern
    category: conventions
    summary: "Log formatter does not suppress tracebacks, and nothing tests it"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:332"
  - id: F006
    severity: concern
    category: requirements
    summary: "Model constraints and rendering are underspecified in Task 8"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:139"
  - id: F007
    severity: concern
    category: feasibility
    summary: "Task 14's models do not fit the fixtures as written"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:235"
  - id: F008
    severity: concern
    category: test-coverage
    summary: "Task 2's subclass invariant has no test"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:76"
  - id: F009
    severity: concern
    category: feasibility
    summary: "Timeout test cannot find the grandchild's PID and is flaky as written"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:180"
  - id: F010
    severity: concern
    category: ambiguity
    summary: "Malformed and duplicate repository keys may not name the key"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:105"
  - id: F011
    severity: concern
    category: ambiguity
    summary: "Dev dependencies lack `--dev`, and no build backend is named"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:54"
  - id: F012
    severity: concern
    category: feasibility
    summary: "Pytest `pythonpath` is needed, not optional"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:193"
  - id: F013
    severity: concern
    category: size
    summary: "Task 15 likely exceeds the source-file size limit"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:240"
  - id: F014
    severity: concern
    category: conventions
    summary: "Checklist format is missing on many subitems"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:53"
  - id: F015
    severity: concern
    category: conventions
    summary: "Eight tasks have no success criteria"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:78"
  - id: F016
    severity: concern
    category: test-coverage
    summary: "Report behavior required by the design has no automated test"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:315"
  - id: F017
    severity: concern
    category: sequencing
    summary: "Task 23 leaves the user's configuration in an unrecoverable state on failure"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:357"
  - id: F018
    severity: concern
    category: ambiguity
    summary: "Task 23 contains a human check and an unspecified edit"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:361"
  - id: F019
    severity: concern
    category: sequencing
    summary: "Commit marker sits after the walkthrough, which can block"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:377"
  - id: F020
    severity: concern
    category: ambiguity
    summary: "Example in the escape function is the character it should escape"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:302"
  - id: F021
    severity: note
    category: test-coverage
    summary: "Task 7 types are tested only through later tasks"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:132"
  - id: F022
    severity: note
    category: ambiguity
    summary: "Task 13's query and login-replacement wording needs clarifying"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:210"
  - id: F023
    severity: note
    category: ambiguity
    summary: "Report rendering leaves two absent-value cases unspecified"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:303"
  - id: F024
    severity: note
    category: size
    summary: "Task 21 bundles three concerns and leaves two paths untested"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:325"
  - id: F025
    severity: note
    category: test-coverage
    summary: "Subprocess and CLI failure paths are tested only at the port level"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:341"
  - id: F026
    severity: note
    category: requirements
    summary: "Import test omits `review_agent.process`"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:349"
  - id: F027
    severity: note
    category: conventions
    summary: "Ruff configuration should use the lint table"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:56"
  - id: F028
    severity: note
    category: process
    summary: "Task file is untracked and its date looks off"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:10"
  - id: F029
    severity: note
    category: process
    summary: "Target-branch claim could not be verified"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:35"
  - id: F030
    severity: pass
    category: coverage
    summary: "Design criteria map to tasks"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:398"
  - id: F031
    severity: pass
    category: sequencing
    summary: "Sequencing respects dependencies"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:309"
  - id: F032
    severity: pass
    category: rules
    summary: "Existing artifacts match what the tasks say"
    location: "project-documents/ai-project-guide/project-guides/rules/python.md:58"
  - id: F033
    severity: pass
    category: sequencing
    summary: "Test-with pattern is followed"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:250"
  - id: F034
    severity: pass
    category: size
    summary: "File length is within the guideline"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:377"
---

# Review: tasks — slice 100

**Verdict:** FAIL
**Model:** claude-haiku-5-5

## Findings

### [FAIL] Load test has no CI gate

Task 16 adds `tests/load/test_github_paging.py` for the `GitHubHost` network path. `python.md:57` says "CI must gate load tests for slices touching these paths", and the review criteria require a CI wiring task whenever a load test exists. No task wires CI. The design excludes CI and defers it to slice 106 (design line 71), so the design conflicts with the rule. Add a CI wiring task to this slice. The guide's `project-guides/ci/python/ci.yml` runs `uv run pytest`, which collects `tests/load`, so adopting it would gate the test. The four local checks run the test too, but nothing gates a merge.

### [FAIL] Task 13's comparison contradicts the threads query

Task 13 requires each response to have "the fields Interfaces Required lists". Design line 85 says `comments.nodes` gives `id`, and the sentence sits under `reviewThreads.nodes`, so it reads as thread comments. The threads query at design line 195 asks thread comments for `author`, `body`, `createdAt` and `url` only, with no `id`. The `ThreadComment` type (design line 330) has no `id` either. If the sentence means thread comments, the comparison fails and Task 13 must stop at its BLOCKED clause (line 225). If it means top-level comments, those do have `id` (design line 204), so the sentence is misplaced. Correct the design sentence before Task 13 runs.

### [FAIL] Task 22's full-output test cannot replay the recorded threads

Task 21 builds `GitHubHost(ctx.obj, PAGE_SIZE)` with `PAGE_SIZE = 100` (line 334; design line 183). Task 13 records the threads only at `pageSize=4` (line 215; design line 87). Task 12 matches argv exactly (line 195), so the CLI's threads call fails the replay. Task 22's "full output on the recorded fixtures" (line 341) cannot pass with these fixtures. Fix: in Task 13, record one threads call at `PAGE_SIZE` (one page, all six threads, `hasNextPage` false) and have Task 22 use it. Design line 418 needs the same change.

### [CONCERN] Top-level handler placement is unspecified

Task 1 registers `review_agent.cli:app` as the console script (line 55), and `CliRunner` calls the Typer app directly (line 340). A `try/except` in a `main()` wrapper around `app()` would run in neither case, so `error:` and exit 1 would never be produced. Task 21 does not say where the handler lives. It must sit inside the Typer invocation, for example in a Click group subclass that overrides `invoke`, or in the `findings` body. Name the mechanism.

### [CONCERN] Log formatter does not suppress tracebacks, and nothing tests it

Line 332 requires "no traceback". The standard `logging.Formatter.format` appends the traceback whenever `record.exc_info` is set, and every D8 handler calls `logger.exception`. A plain `Formatter("%(name)s: %(message)s")` would print the traceback. The task should say to override `format`. Task 22 (line 347) counts log lines but does not check for the absence of a traceback.

### [CONCERN] Model constraints and rendering are underspecified in Task 8

D6 (design line 252) makes `review_submitted_at` and `started_at` timezone-aware. Pydantic accepts naive datetimes by default, so a record with `"started_at": "2026-11-17T17:25:16"` would parse, and slice 103 would later compare naive with aware values. Task 8 does not say to reject naive values, and no test in Task 9 (lines 152–155) checks it. Line 141 does not say how to serialize the JSON. `json.dumps` of a model with `datetime` fields raises `TypeError`, so the task should name `model_dump_json`.

### [CONCERN] Task 14's models do not fit the fixtures as written

Line 235 requires every Task 13 fixture to validate against its model, but:
- `pull-request-not-found.json` has `"pullRequest": null` (design line 90), so the pull-request model must allow `None`. Line 233 does not say so.
- The inner `pageInfo { hasNextPage }` inside each thread's `comments` (design line 194) has no `endCursor`. A shared `PageInfo` model requiring `endCursor` fails the threads fixture. `endCursor` can also be null at the end of a list.
- `state` should be typed as `PullRequestState`, so an unknown value becomes a validation error and a `HostError`, not a `ValueError` later.
- Thread comments and top-level comments have different shapes (top-level has `id`). Line 233 says "comment node" without separating them.

### [CONCERN] Task 2's subclass invariant has no test

"Every subclass is a `ReviewAgentError`" is a success criterion, but no test asserts it, and the four checks cannot detect a subclass that is not one. D8 (design line 281) relies on it so that `CommandStartError`, `CommandTimedOutError` and `CommandOutputError` reach the top-level handler. Task 4 asserts only `TargetError`. Add a parametrized `issubclass` test right after Task 2.

### [CONCERN] Timeout test cannot find the grandchild's PID and is flaky as written

The runner raises `CommandTimedOutError` without output (line 169), so the test has no channel for the grandchild's PID. The child must write the PID to a file under `tmp_path`, and the task should say so. After SIGKILL the grandchild stays a zombie until its new parent reaps it, and `os.kill(pid, 0)` succeeds on a zombie. The "no longer running" check must poll for a short bounded time.

### [CONCERN] Malformed and duplicate repository keys may not name the key

Line 109 covers `ValidationError` naming keys in TOML form. A malformed key and a duplicate after lowercasing (line 105; design line 173) are checked in a validator on the mapping. Pydantic reports that location as `("repositories",)`, not the key, so the message will not name the key unless the code puts it there. Design line 406 and Task 6 (line 118) require the key. The task should also say the duplicate check runs before the dict is built, or one key silently overwrites the other.

### [CONCERN] Dev dependencies lack `--dev`, and no build backend is named

"Add them with `uv add`" does not say `--dev` for `ruff`, `pyright` and `pytest`. Plain `uv add` puts them in runtime dependencies, which line 54 says they are not. The guide's CI runs `uv sync --locked --dev` (`ci.yml:37`), so these tools belong in the dev group. Task 1 also names no `[build-system]`, though Task 23 runs `uv tool install --reinstall .` and the console script depends on the build. Name the backend or state uv's default.

### [CONCERN] Pytest `pythonpath` is needed, not optional

Line 193 says "configure pytest's `pythonpath` if needed". It is needed. Pytest's default import mode puts a test file's own directory on `sys.path`. `tests/load/test_github_paging.py` (Task 16) therefore cannot import `tests/support/replaying_runner.py` unless `tests` is on the path. Make the setting required in Task 12 and name the import path it creates.

### [CONCERN] Task 15 likely exceeds the source-file size limit

Task 15 puts the constants, constructor, argument building, environment, response reading (errors, exit codes, JSON, validation), paging, and four reads with their mapping to port types into `host/github.py`. That is likely near or past the ~300-line limit in CLAUDE.md, before counting docstrings. Effort 4/5 covers difficulty but not size. Name a sibling module for the response-to-port mapping, such as `host/github_mapping.py`.

### [CONCERN] Checklist format is missing on many subitems

CLAUDE.md line 103 requires "Each item and subitem should have a `[ ]` checkbox". These subitems have none: Task 1 (lines 53–57), Task 3 (84–85), Task 5 (104–105), Task 8 (144–146), Task 10 (168–172), Task 12 (194–197), Task 17 (275–279), Task 19 (304–308), Task 21 (331–333). Every Task 23 step (lines 359–366) has no checkbox at all, so the steps cannot be checked off.

### [CONCERN] Eight tasks have no success criteria

Guide 005 (lines 80–83) requires each task to have success criteria. Tasks 3, 5, 8, 10, 15, 17, 19 and 21 have no "Success criteria" block. The global four-check rule (line 42) applies to all of them but does not check behavior. Add a block per task that names the behavior its tests verify, or point to the test task that verifies it.

### [CONCERN] Report behavior required by the design has no automated test

Design functional criteria (lines 402–404) require every comment printed in full, resolved threads not printed, unresolved threads by others counted and listed with their content withheld, the `Left out` line, and the marks `[outdated]`, `[answered by the operator]` and `[not given to the worker]`. No test covers these. Task 20 (lines 315–319) covers escaping, the `Ignored` line, the round-record lines and the deleted-user label. Task 22 (line 341) checks only the header, `Findings: 2` and the paths. Task 23 checks by eye and does not name these lines. Add a fixture with an outdated thread, an answered thread, an untrusted comment and an excluded thread, and assert each of them.

### [CONCERN] Task 23 leaves the user's configuration in an unrecoverable state on failure

Task 23 edits the real `~/.config/review-agent/config.toml`. Step 3 creates it. Steps 5 and 7 change or remove `reviewers`. Step 6 expects the step-3 file, and step 8 needs it restored (design line 496). Step 2 needs no file at all (design line 455). The only instruction is to copy the file aside and restore it at the end. The task does not say:
- what file state each step needs, including removing the file before step 2;
- to delete a file that step 3 created when none existed before;
- to restore on BLOCKED. Stopping at BLOCKED would otherwise leave the wrong `reviewers` line in place.

Specify the state for each step and make cleanup run on every exit path.

### [CONCERN] Task 23 contains a human check and an unspecified edit

Step 3–4 says "Compare them with the pull request's page", a visual check that an AI cannot perform. Guide 005 excludes human-centric tasks. Specify a check the AI can run, for example a GraphQL query counting unresolved threads and their first-comment authors, and compare the result with the `findings` output. Step 5 (line 362) says "a reviewer with no threads" but not what to write into `reviewers`. Design line 484 says to change it to a login with no threads. Name the login or the rule for choosing one.

### [CONCERN] Commit marker sits after the walkthrough, which can block

Tasks 21–22 are working and tested, but the only marker comes after Task 23. Task 23 can stop at BLOCKED, at line 368 or line 370 (no Copilot-reviewed pull request). Then the Task 21–22 code stays uncommitted. Guide 005 (lines 128–129) says to place markers at working, tested points. Move the marker to after Task 22 and make Task 23 a non-commit step.

### [CONCERN] Example in the escape function is the character it should escape

The example "a visible escape such as `\x1b` or `‮`" uses the raw U+202E character in its second example, which is the character the function must escape. An implementer copying the example would emit the control character itself. Write `\u202e`.

### [NOTE] Task 7 types are tested only through later tasks

Task 7 has no test of its own, and its success criterion says the types are "tested through Tasks 9, 16 and 18". Test-with grouping (guide 005 line 96) allows that. The grouped test covers each type, but `created_at` as timezone-aware is not asserted anywhere.

### [NOTE] Task 13's query and login-replacement wording needs clarifying

- "Exactly as D4 gives them" cannot apply to the comments query, which D4 describes in prose (design line 204). Say to derive it from that description.
- Line 212 says "Save each call's stdout, unchanged", and line 219 replaces the login. State that replacement happens after saving.
- "Passing the query text from `github_queries.py`" has no mechanism. Name one, such as `uv run python -c` printing the constant.

### [NOTE] Report rendering leaves two absent-value cases unspecified

`Finding.line` may be absent (design line 237), and the layout prints `path:line`. The task does not say what to print. Design line 225 names `(deleted user)` for comment headings and the `Left out` line, but not for a pull request's `Author` line.

### [NOTE] Task 21 bundles three concerns and leaves two paths untested

Task 21 covers `read_review_state`, the logging and stream setup, and the command plus top-level handler, at effort 4/5. The `BrokenPipeError` branch (line 335) has no test. "Removes the handler it added on an earlier call" needs a module-level reference that the task does not name.

### [NOTE] Subprocess and CLI failure paths are tested only at the port level

Design functional criterion (line 409) lists "cannot be started, timed out, not signed in". Task 16 covers pass-through at the port. Task 22 covers only not-found at the CLI level.

### [NOTE] Import test omits `review_agent.process`

Slice 101 imports `CommandRunner` from `process` (design Integration line 387). The import test (line 349) does not list `review_agent.process`, so the isolation check does not cover it directly.

### [NOTE] Ruff configuration should use the lint table

The baseline puts `select` under `[lint]` (`ruff.toml:9–10`). Task 1 says `[tool.ruff]`. The correct table in `pyproject.toml` is `[tool.ruff.lint]`, which avoids a deprecation warning, and `D1` per-file ignores belong under `[tool.ruff.lint.per-file-ignores]`.

### [NOTE] Task file is untracked and its date looks off

The task directory is untracked on `main`, so its planning commit (`git.md`) has not been made. Task 1's branch will carry the file, so marker commits must not include it by accident. The frontmatter `dateUpdated: 20261123` is after today's date, 2026-11-22.

### [NOTE] Target-branch claim could not be verified

The task says the target is `main` because `cf config get git.integration_branch` is empty. I could not run `cf`, and `.context-forge.local.toml`, which `.gitignore:1` names, is absent here. This claim remains unverified.

### [PASS] Design criteria map to tasks

Technical criteria (lines 415–433) and integration criteria (lines 437–438) map to specific tasks. Functional criteria map except for the gaps in the report-coverage and CLI-failure findings above.

### [PASS] Sequencing respects dependencies

Each package precedes its users. `ReviewState` is created in Task 19 before Task 21 uses it. Task 12 follows the `CommandRunner` it implements, and there are no cycles.

### [PASS] Existing artifacts match what the tasks say

`.gitignore` holds one line (`.gitignore:1`). `ruff.toml` has line length 88 and the expected rule list (`ruff.toml:4`, `:10`). The pyright block in `python.md:58–67` matches Task 1 line 57. CLAUDE.md's branch and commit rules match Tasks 1 and 23. Slice 101's name matches the architecture (`100-slices.review-loop.md:19`).

### [PASS] Test-with pattern is followed

Each implementation group is followed by its tests: Tasks 3→4, 5→6, 7–8→9, 10→11, 15→16, 17→18, 19→20, 21→22. Task 13 and Task 14 carry their own tests.

### [PASS] File length is within the guideline

The file is 377 lines, under the 450-line limit in guide 005 (line 71). It does not need splitting.

### Run Digest

- Response length: 23491 chars
- Response is newline-free: no
- Tool calls made: 17
- Tool calls failed: 1
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 18
- Tokens — prompt / cached / cache write / completion / reasoning: 642546 / 475096 / 167438 / 129036 / not computed
- Duration: 550.3 s
- Cost: $0.36 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 34
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 34
- Finding-shaped matches — surviving validation: 34
