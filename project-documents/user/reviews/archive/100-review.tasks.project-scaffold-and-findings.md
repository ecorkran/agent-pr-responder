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
reviewedSha: 3e962562127cf719235bad9904e4489f6a34d6f8
reviewedBlob: 440a7bfaa9930cd2bda074bee424183be1c77d39
reviewedBlobCurrent: false
revision_number: 1
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 20
injected:
  - key: input
    path: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md"
    chars: 38373
    sha256: 6e94c8a4cb1230fa36868bb3488fb34065f31eacee8d98d62569cd9d61b5e774
    whole: true
  - key: against
    path: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
    chars: 47421
    sha256: ca39bcaa06e6186d83c8571245a3f1e923a52ce6222744d809dc36e65e58fe29
    whole: true
filesRead:
  - ".gitignore"
  - "CLAUDE.md"
  - "project-documents/ai-project-guide/project-guides/rules/python.md"
  - "project-documents/ai-project-guide/project-guides/lint/python/ruff.toml"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "project-documents/ai-project-guide/project-guides/rules/testing.md"
  - "project-documents/ai-project-guide/project-guides/ci/python/ci.yml"
  - "project-documents/ai-project-guide/project-guides/guide.ai-project.005-task-breakdown.md"
  - "project-documents/ai-project-guide/project-guides/guide.ai-project.process.md"
searches:
  - "list_files project-documents/ai-project-guide/**/* in ."
  - "list_files **/*.{py,toml,lock,md} in ."
  - "grep (?i)(load test|latency|throughput|NFR|non-functional|performance|CI\\b|gate|tests/load|within|seconds|budget) in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-arch.review-loop.md"
  - "list_files {src,tests,pyproject.toml,uv.lock,LICENSE,.python-version} in ."
  - "list_files project-documents/user/**/* in ."
  - "grep (?i)(L1|L2|L3|checkbox|Effort|BLOCKED) in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides/guide.ai-project.process.md"
  - "grep (?i)(extend-exclude|\\[tool\\.ruff) in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides"
  - "list_files */pyproject.toml in /Users/manta/source/repos"
  - "list_files **/click/utils.py in /Users/manta/.local"
  - "grep file\\.flush\\(\\) in /Users/manta/.local/share/uv/tools/squadron-ai/lib/python3.14/site-packages/click/utils.py"
  - "list_files **/uv_build*/**/__init__.py in /Users/manta/.cache/uv"
sectionsInDocument: 25
sectionsCovered: 25
effort: xhigh
turns: 21
promptTokens: 1097668
cachedTokens: 946457
cacheWriteTokens: 151193
completionTokens: 148663
durationSeconds: 651.2
costUsd: 0.421386
costBasis: provider
runId: run-20261123-p456-7b005091
squadronVersion: 0.24.37
findings:
  - id: F001
    severity: fail
    category: data-safety
    summary: "Task 23 can overwrite the user's real configuration on a rerun"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:394"
  - id: F002
    severity: concern
    category: ci
    summary: "No task owns the CI gate for the load test"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:37"
  - id: F003
    severity: concern
    category: sequencing
    summary: "Nine success criteria depend on later tasks, against the guide's ordering rule"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:91"
  - id: F004
    severity: concern
    category: sequencing
    summary: "The operator comparison is used before the rule that defines it"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:297"
  - id: F005
    severity: concern
    category: error-handling
    summary: "A non-table `repositories` value escapes the config loader unwrapped"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:112"
  - id: F006
    severity: concern
    category: error-handling
    summary: "Two unhandled responses in the paged GitHub reads"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:268"
  - id: F007
    severity: concern
    category: sizing
    summary: "Task 15 is too large for one task"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:261"
  - id: F008
    severity: concern
    category: sizing
    summary: "Task 21 bundles four concerns, including process-wide logging state"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:356"
  - id: F009
    severity: concern
    category: sizing
    summary: "Task 19 bundles three concerns, and its renderer will likely exceed the function-length rule"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:324"
  - id: F010
    severity: concern
    category: commit-cadence
    summary: "Task 23's check-offs have no commit"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:392"
  - id: F011
    severity: concern
    category: coverage
    summary: "The walkthrough skips the design's comparison with the pull request's page"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:404"
  - id: F012
    severity: concern
    category: spec-fidelity
    summary: "The ruff baseline is copied incompletely"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:58"
  - id: F013
    severity: concern
    category: spec-fidelity
    summary: "Task 3 narrows the URL tail that D2 leaves open"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:88"
  - id: F014
    severity: note
    category: existing-code
    summary: "Task 1: `uv init`'s defaults and the callback's body"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:57"
  - id: F015
    severity: note
    category: proportionality
    summary: "Task 2's test checks nothing the criteria need"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:78"
  - id: F016
    severity: note
    category: proportionality
    summary: "Task 12's own test covers the test double, which no criterion requires"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:213"
  - id: F017
    severity: note
    category: sizing
    summary: "Task 8 bundles six pieces"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:143"
  - id: F018
    severity: note
    category: spec-fidelity
    summary: "Rendered round records are not normalised to UTC"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:150"
  - id: F019
    severity: note
    category: tests
    summary: "Task 9 does not test a marked comment with no fenced block"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:165"
  - id: F020
    severity: note
    category: error-handling
    summary: "Task 10 must reap the child after killing its group"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:180"
  - id: F021
    severity: note
    category: tests
    summary: "Task 11's polling needs an allowed handler, and its PID-file read can race"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:193"
  - id: F022
    severity: note
    category: tests
    summary: "Task 14 does not test that an unknown `state` fails validation"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:250"
  - id: F023
    severity: note
    category: tests
    summary: "Escape tests check four characters, not the ranges D7 lists"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:345"
  - id: F024
    severity: note
    category: spec-fidelity
    summary: "`gh-version.txt` is in the wrong directory"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:232"
  - id: F025
    severity: note
    category: coverage
    summary: "No command-level test for a non-URL argument"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:374"
  - id: F026
    severity: pass
    category: spec-fidelity
    summary: "Pyright block matches the guide"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:59"
  - id: F027
    severity: pass
    category: existing-code
    summary: "Repository facts in the Context Summary hold"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:7"
  - id: F028
    severity: pass
    category: error-handling
    summary: "`click.echo` flushes, so the BrokenPipe path fires inside the block"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:366"
---

# Review: tasks — slice 100

**Verdict:** FAIL
**Model:** claude-haiku-5-5

## Findings

### [FAIL] Task 23 can overwrite the user's real configuration on a rerun

Line 394 moves an existing `config.toml` to `config.toml.before-slice-100` before step 2, and `mv` silently replaces any backup already there. Line 410's cleanup deletes `config.toml` and moves the backup back. If a run is killed after step 3 writes the walkthrough file and before cleanup, the next run moves that walkthrough file over the backup, which holds the user's original. Cleanup then restores the walkthrough file, and the original is gone. Line 418 ("in the state it was in before step 2") cannot be met. Fix: stop with a `BLOCKED:` line if the backup already exists; before cleanup deletes `config.toml`, confirm it holds the step 3 content; and have the task say how to resume after an interruption.

### [CONCERN] No task owns the CI gate for the load test

`rules/python.md:57` says "CI must gate load tests for slices touching these paths." `GitHubHost` is on the network path, and Task 16 adds `tests/load/`. Line 37 defers the gate to slice 106, but that entry (`project-documents/user/architecture/100-slices.review-loop.md:26`) says only "CI on the public repo", and line 37 says the issue was not filed. The CI template (`project-guides/ci/python/ci.yml:48`) runs `uv run pytest`, which would collect `tests/load`, so the test will probably run once CI exists. Nothing assigns or tracks the gate, though. Fix: name the load-test gate in slice 106's entry or design, and file the issue.

### [CONCERN] Nine success criteria depend on later tasks, against the guide's ordering rule

Nine implementation tasks have a success criterion that only a later task satisfies: Task 3 (line 91, "Task 4's tests pass"), Task 5 (119), Task 7 (141), Task 8 (157), Task 10 (185), Task 15 (271), Task 17 (306), Task 19 (339), and Task 21 (369). `guide.ai-project.005-task-breakdown.md:147` requires every task to be "completable, and checkable, in order" and puts each criterion's check next to the work it verifies. Fix: move each test check into its test task, and keep the implementation task's criteria to the four checks passing.

### [CONCERN] The operator comparison is used before the rule that defines it

Line 297 defines `login_in` in Task 17 and says it is "the only place logins are compared." Task 8's `find_round_record` must decide whether a comment is "by the operator" (lines 153–154), and Task 19 prints "(not the operator)" (line 332). Both come before Task 17. As written, Task 8 can use `==`, which breaks the rule and the case-insensitivity the design requires (design line 173). Fix: define `login_in` before Task 8, for example in Task 5 or a shared module, and have Tasks 8 and 19 use it.

### [CONCERN] A non-table `repositories` value escapes the config loader unwrapped

The `mode="before"` validator on `repositories` assumes a mapping. For `repositories = "x"` or an array, calling `.items()` raises `AttributeError`. Pydantic converts only `ValueError` and `AssertionError` raised in validators, so the `AttributeError` reaches the user unwrapped, against D8 (design line 274) and Task 6's rule that every failure is a `ConfigError`. The task also does not say what happens when the table is absent. The design says "There are no defaults" (design line 171), so a file with no `repositories` must be a `ConfigError` naming `repositories`, not an empty mapping. Fix: state both cases in Task 5 and add them to Task 6.

### [CONCERN] Two unhandled responses in the paged GitHub reads

(a) `hasNextPage` true with a null `endCursor`. Line 251 makes `endCursor` optional, and line 268 says each later call passes the previous `endCursor`. With a null cursor, the next call omits `cursor` and re-reads page 1, duplicating threads until the tenth-page check raises a misleading error. (b) `pullRequest` null (line 249) with no `errors` array. The order on line 267 does not catch it, so the mapping would read a field of `None`. Fix: specify a `HostError` naming the read for both cases, and add both to Task 16's tests.

### [CONCERN] Task 15 is too large for one task

Effort 4/5 covers the `gh` argument and environment layer, the three-step response error order, paging with a bound, and five mapping functions in a second file. The guide asks for "one concern per task" (line 81) and separate sub-tasks for similar components (line 85). Fix: split into (a) argument list, environment and response reading in `github.py`; (b) paging; (c) `github_mapping.py`, each followed by its tests.

### [CONCERN] Task 21 bundles four concerns, including process-wide logging state

Task 21 covers `read_review_state`, a callback that installs a module-level handler, a custom formatter, the `report_errors` boundary, and the command. The logging part has its own rules: one handler, bound to the current stderr, no traceback. Fix: split into 21a (`read_review_state`, with a test that no host call happens before the lookup) and 21b (callback, formatter, `report_errors`, command), with the command tests in Task 22.

### [CONCERN] Task 19 bundles three concerns, and its renderer will likely exceed the function-length rule

Task 19 has the escape function, the `ReviewState` dataclass, and the full report renderer. The renderer covers the header, round record, findings, comments, marks and the `Left out` line. `CLAUDE.md:41` sets functions at about 50 lines, and the renderer will likely exceed that. Fix: split the escape and `ReviewState` from the renderer, and split the renderer into per-section helpers in its own file.

### [CONCERN] Task 23's check-offs have no commit

Line 392 says the check-offs "go into the next commit on the branch," but Task 22's marker is the last one, so nothing follows it. Task 23's check-offs and any `BLOCKED:` notes would stay uncommitted at Phase 7. `CLAUDE.md:65` forbids commits that only check boxes, so they must ride with other work. Fix: move Task 23 before the marker after Task 22, so its check-offs go into that commit. The walkthrough changes no code.

### [CONCERN] The walkthrough skips the design's comparison with the pull request's page

The design (line 482) says to "Compare the entries with the unresolved conversations on the pull request's page." Step 4 instead counts threads with the same `REVIEW_THREADS_QUERY` the command uses, so it cannot catch a wrong query or a wrong selection. Fix: add the design's comparison, a person reading the page and recording the matching paths and first-comment authors in the step.

### [CONCERN] The ruff baseline is copied incompletely

Line 58 says "the baseline from `ruff.toml` plus `D1`", but the baseline's top-level `extend-exclude = ["*.md"]` (`project-guides/lint/python/ruff.toml:7`) is missing. The file's comments (lines 5–6) say ruff formats and lints Python blocks in Markdown and that the guide's docs hold deliberately wrong examples. Without the exclude, the four checks can fail on `project-documents/`. Fix: copy `extend-exclude` into `[tool.ruff]`.

### [CONCERN] Task 3 narrows the URL tail that D2 leaves open

D2 says "with anything after the number ignored" (design line 154). Line 88 accepts only `/`, `?`, `#` or the end. So `…/pull/15081.diff` and `.patch`, which people paste, are rejected though the design's literal reading accepts them. The task cannot follow both. Fix: match the design, or change D2 to list the accepted tails and say so.

### [NOTE] Task 1: `uv init`'s defaults and the callback's body

I could not run `uv` here. As I recall, `uv init --package` writes a `[project.scripts]` entry pointing at `review_agent:main` and a `main()` stub in `__init__.py`. The task should say to replace that entry, not add a second one. Line 63 says the callback has "an empty body", which is not valid Python without `pass`; the callback needs a docstring under D1.

### [NOTE] Task 2's test checks nothing the criteria need

The `issubclass` test over nine classes restates what the class statements guarantee. No design criterion asks for it. Cut it, or keep it as a one-line check inside Task 22.

### [NOTE] Task 12's own test covers the test double, which no criterion requires

The design asks for the replay tests through `GitHubHost` and the command, not for tests of the double. Keep the test if you want a check on the double's mismatch errors, or cut it.

### [NOTE] Task 8 bundles six pieces

Enums, models, lookup, render, parse and find are one package with about seven files. Consider a split between models and enums, and the three functions.

### [NOTE] Rendered round records are not normalised to UTC

Design line 252 says `started_at` is "a timezone-aware datetime in UTC, written as ISO 8601." Line 150 renders with `model_dump_json()`, which keeps the input's offset. Add a conversion to UTC before rendering, and a test with a non-UTC input.

### [NOTE] Task 9 does not test a marked comment with no fenced block

Task 8 (line 151) makes a missing block a `RoundRecordError`, but no test covers it. Nor does any test check that the rendered summary holds no `reason` text (line 150).

### [NOTE] Task 10 must reap the child after killing its group

Line 180 says to kill the group and then raise. Without a bounded `wait()` or `communicate()` after the kill, the child is never reaped.

### [NOTE] Task 11's polling needs an allowed handler, and its PID-file read can race

Line 41 forbids handlers that D6 and D8 do not name, but the poll must catch `ProcessLookupError` to detect that the process is gone. That needs a specific exception with a comment, which `python.md:39` allows. The PID file is read after a one-second timeout, so a slow child fails with `FileNotFoundError`. Use a longer timeout (for example 3 s), and have the test report a missing file clearly.

### [NOTE] Task 14 does not test that an unknown `state` fails validation

Line 250 says an unknown `state` must fail validation, but no test in Tasks 14 or 16 checks it. Task 14's test file appears only in its success criteria, not as a test task.

### [NOTE] Escape tests check four characters, not the ranges D7 lists

Line 345 tests ESC, U+202E, U+2028 and NUL. D7 (design line 262) lists C0, C1, DEL, U+202A–U+202E, U+2066–U+2069, U+2028 and U+2029. Add a parametrised test covering the range ends (U+007F, U+0080, U+009F, U+202A, U+2066, U+2069, U+2029) and printable characters that must not be escaped.

### [NOTE] `gh-version.txt` is in the wrong directory

Line 232 places it in `tests/fixtures/github/`. The design (line 517) says `tests/fixtures/gh-version.txt`.

### [NOTE] No command-level test for a non-URL argument

The design (line 407) requires an error for a non-URL argument. Task 4 tests the parser, but no test drives `findings not-a-url` through the command, so the `TargetError` → `error:` → exit 1 path is untested. Add one case to Task 22.

### [PASS] Pyright block matches the guide

`include`, `typeCheckingMode`, and the other lines match `project-guides/rules/python.md:60–67`, so "unchanged" in Task 1 is accurate.

### [PASS] Repository facts in the Context Summary hold

`.gitignore` holds one line (`.context-forge.local.toml`). There is no `src/`, `tests/`, `pyproject.toml` or `uv.lock`. Slice 106 includes CI (`100-slices.review-loop.md:26`), and slice 101's dependency on this slice matches the design.

### [PASS] `click.echo` flushes, so the BrokenPipe path fires inside the block

Click's `echo` calls `file.flush()` after writing (`click/utils.py:334` in an installed copy). A closed pipe therefore raises `BrokenPipeError` inside `report_errors()`, as Task 21 assumes.

### Run Digest

- Response length: 18550 chars
- Response is newline-free: no
- Tool calls made: 20
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 21
- Tokens — prompt / cached / cache write / completion / reasoning: 1097668 / 946457 / 151193 / 148663 / not computed
- Duration: 651.2 s
- Cost: $0.42 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 28
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 28
- Finding-shaped matches — surviving validation: 28
