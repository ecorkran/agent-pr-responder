---
docType: review
layer: project
reviewType: tasks
slice: project-scaffold-and-findings
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261122
dateUpdated: 20261122
reviewedSha: 19cdc5dfd17411970af594b0732000480ad49cd7
reviewedBlob: d1b97a1230ca01b32aa8da15a5db9c3a6c433e9d
reviewedBlobCurrent: false
revision_number: 2
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 23
injected:
  - key: input
    path: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md"
    chars: 44062
    sha256: 72948f9bb3900a1ab9989011b571a8e0c90f4ed7ea6771cf90971eacc4dcf339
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
  - "project-documents/ai-project-guide/project-guides/lint/python/required"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "project-documents/ai-project-guide/project-guides/rules/testing.md"
  - "project-documents/ai-project-guide/project-guides/rules/git.md"
  - "project-documents/ai-project-guide/file-naming-conventions.md"
  - "project-documents/user/architecture/100-arch.review-loop.md"
  - "project-documents/ai-project-guide/project-guides/ci/python/ci.yml"
searches:
  - "list_files pyproject.toml in ."
  - "list_files {src,tests}/**/* in ."
  - "list_files project-documents/ai-project-guide/project-guides/lint/python/* in ."
  - "list_files project-documents/ai-project-guide/project-guides/rules/* in ."
  - "list_files project-documents/user/architecture/*.md in ."
  - "list_files **/file-naming-conventions.md in ."
  - "list_files CLAUDE.md in ."
  - "list_files * in ."
  - "list_files .github/**/* in ."
  - "list_files {LICENSE*,README*,.python-version,.env*} in ."
  - "list_files **/*.py in ."
  - "list_files **/{pyproject.toml,uv.lock,conftest.py,test_*.py,setup.cfg,pytest.ini,tox.ini} in ."
  - "grep review-agent|review_agent in /Users/manta/source/repos/manta/agent-kit"
sectionsInDocument: 32
sectionsCovered: 32
effort: xhigh
turns: 24
promptTokens: 892025
cachedTokens: 722479
cacheWriteTokens: 169532
completionTokens: 168843
durationSeconds: 715.7
costUsd: 0.476527
costBasis: provider
runId: run-20261123-p456-7b005091
squadronVersion: 0.24.37
findings:
  - id: F001
    severity: fail
    category: ci-gating
    summary: "Load-test CI gate deferred to slice 106, against the Python rule"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:37"
  - id: F002
    severity: concern
    category: sequencing
    summary: "Walkthrough cleanup never removes a stale walkthrough config"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:474"
  - id: F003
    severity: concern
    category: privacy
    summary: "Blocked notes can commit the operator's login to a repository that becomes public"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:486"
  - id: F004
    severity: concern
    category: sequencing
    summary: "Step 9 does not require an unresolved Copilot thread"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:483"
  - id: F005
    severity: concern
    category: fixtures
    summary: "First-page recording does not say to omit `cursor`"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:237"
  - id: F006
    severity: concern
    category: error-handling
    summary: "A second `communicate()` timeout is unhandled"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:192"
  - id: F007
    severity: concern
    category: testing
    summary: "Load test does not exercise the network path, and its data shape is unspecified"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:314"
  - id: F008
    severity: concern
    category: security
    summary: "`.gitignore` omits `.env`, which the general rules require"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:62"
  - id: F009
    severity: note
    category: fixtures
    summary: "Hand-written responses are not labelled or kept out of fixtures in Tasks 17 and 19"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:289"
  - id: F010
    severity: note
    category: ambiguity
    summary: "\"2 unresolved in each case\" is ambiguous, and the pages are not compared with `threads.json`"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:246"
  - id: F011
    severity: note
    category: testing
    summary: "Walkthrough step 4 compares counts and paths only"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:478"
  - id: F012
    severity: note
    category: proportionality
    summary: "Tests beyond the success criteria: Task 13's runner tests and Task 29's BrokenPipe test"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:225"
  - id: F013
    severity: note
    category: testing
    summary: "Real runner's non-zero exit is not tested"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:208"
  - id: F014
    severity: note
    category: design-consistency
    summary: "The design says parse and render live in one module; its component table says a package"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:244"
  - id: F015
    severity: note
    category: design-consistency
    summary: "Modules and a function that the design does not list"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:140"
  - id: F016
    severity: note
    category: proportionality
    summary: "Granularity: Task 2 is too small to stand alone; Tasks 5 and 28 are large"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:74"
  - id: F017
    severity: note
    category: proportionality
    summary: "Effort rating in the slice plan does not match the task count"
    location: "project-documents/user/architecture/100-slices.review-loop.md:16"
  - id: F018
    severity: note
    category: ambiguity
    summary: "Task 1 leaves two outputs unspecified"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:61"
  - id: F019
    severity: note
    category: docs
    summary: "Frontmatter date is ahead of today"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:10"
  - id: F020
    severity: note
    category: ambiguity
    summary: "Function-size guidance conflicts between the general rules and the Python rules"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:39"
  - id: F021
    severity: pass
    category: traceability
    summary: "Success criteria trace to tasks"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:398"
  - id: F022
    severity: pass
    category: sequencing
    summary: "Sequencing and test-with pattern"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:49"
  - id: F023
    severity: pass
    category: tooling
    summary: "Lint and type configuration match the guide"
    location: "project-documents/ai-project-guide/project-guides/lint/python/ruff.toml:10"
  - id: F024
    severity: pass
    category: process
    summary: "Commit markers sit at tested points"
    location: "project-documents/user/tasks/100-tasks.project-scaffold-and-findings.md:72"
  - id: F025
    severity: pass
    category: traceability
    summary: "Stated starting state matches the repository"
    location: ".gitignore:1"
---

# Review: tasks — slice 100

**Verdict:** FAIL
**Model:** claude-haiku-5-5

## Findings

### [FAIL] Load-test CI gate deferred to slice 106, against the Python rule

Line 37 says CI is not part of this slice and that the Task 19 load test "runs in the local four checks until then". `rules/python.md:57` says "CI must gate load tests for slices touching these paths". This slice touches the network path, since every host read is a `gh` call (Task 16, L279–281). `rules/python.md:15` also requires `ruff check` in the pre-commit hook and in CI. The slice plan defers CI and the load-test gate to slice 106 (`100-slices.review-loop.md:26`), and the design excludes them (design L71). No task in this file creates a gate for `tests/load/` before slice 106. The guide already ships `project-guides/ci/python/ci.yml`, which runs `uv run pytest` (line 48), so once a workflow exists, `tests/load/` runs in it. The repository has no GitHub remote, but a workflow file can still be written now. Fix: add a CI wiring task to this slice, or have the PM record a waiver for slices 100–105 against the Python rule. Either way the file should say which.

### [CONCERN] Walkthrough cleanup never removes a stale walkthrough config

Suppose the operator had no `config.toml`, and a run stops after step 3 writes the walkthrough file. The next run's "Before step 2" check (L473) applies only when the backup exists. So the unconditional move at L474 renames the walkthrough file to `config.toml.before-slice-100`. The cleanup at L484 then restores it as `config.toml`. That file has the `cli/cli` section, so `findings` keeps accepting that repository, and no later command removes it. Fix: at L474, if `config.toml` begins with the walkthrough line and no backup exists, delete it rather than move it.

### [CONCERN] Blocked notes can commit the operator's login to a repository that becomes public

L486 says a result that differs from the design gets "the command and its output" under a BLOCKED line. Step 4's output includes `Operator {login}` (L478). That text would be committed in the task file. The design forbids the login in committed fixtures (design L433, L527), and the repository becomes public in slice 106 (`100-slices.review-loop.md:26`). Fix: say to replace the login with `operator-login`, or to omit the Operator line, before the output is written into the file.

### [CONCERN] Step 9 does not require an unresolved Copilot thread

Step 9 looks for a pull request with "a review thread started by copilot-pull-request-reviewer" and expects "at least one finding". A resolved thread is not a finding (design D5, L232). A pull request whose Copilot threads are all resolved would pass the search and then fail the step. The step also says "the threads query on candidates" without saying how to run it, since the production query is reachable only through the Python module. Fix: require an unresolved thread started by the reviewer, and name the independent query from step 4 as the way to check candidates.

### [CONCERN] First-page recording does not say to omit `cursor`

L237 says to pass `-f` for `owner`, `name` and `cursor`. Production omits `cursor` on the first call (L279; design L182). A recorder who passes `-f cursor=` sends an empty string, which is not a valid cursor. The recorded first page would then differ from what production sends. Fix: state that `cursor` is omitted for the first call of each list query.

### [CONCERN] A second `communicate()` timeout is unhandled

L192 says to reap the child "with a second communicate() bounded by a short timeout", and then raise `CommandTimedOutError`. The task does not say what happens if that second call also times out. A grandchild that starts its own session (`setsid`) escapes the process-group kill and can keep the pipes open, so the second call can time out too. A raw `subprocess.TimeoutExpired` would then escape. It is not a `ReviewAgentError` and is not in D8's table, so it reaches the top level as a traceback. Fix: specify the handling (for example, close the pipes and `wait()`, then still raise `CommandTimedOutError`), give the bound's value, and add a case that shows it.

### [CONCERN] Load test does not exercise the network path, and its data shape is unspecified

`rules/python.md:57` requires a load test "exercising a realistic configuration" for network paths. Task 19 drives `GitHubHost` through `ReplayingCommandRunner`, so no process starts and `SubprocessCommandRunner` is not run. The design chose this (design L522), but then the task should at least make the payload realistic. The task does not say how many comments each thread has or how large the bodies are. Its time bound is "a constant in the test" with no value and no method for choosing it. This test also runs on every four-check run. Fix: specify a production-size payload (up to 100 comments per thread, realistic body sizes), and say how the time bound is set (for example, a measured run plus a margin).

### [CONCERN] `.gitignore` omits `.env`, which the general rules require

The general rules say to "ensure .env is in .gitignore". Task 1 adds four entries and leaves `.env` out. The current `.gitignore` is one line, `.context-forge.local.toml`, which I confirmed. Fix: add `.env` to the list.

### [NOTE] Hand-written responses are not labelled or kept out of fixtures in Tasks 17 and 19

The design requires hand-written responses to be "labelled as such" and kept out of `tests/fixtures/` (design L419). Task 21 says this (L336). Tasks 17 and 19 do not, but they have no recording for the `errors`-with-exit-0 case or the tenth-page responses (L289, L313). Fix: repeat the sentence in both tasks.

### [NOTE] "2 unresolved in each case" is ambiguous, and the pages are not compared with `threads.json`

Read as "2 unresolved on each page", the sentence contradicts the 2 unresolved in `threads.json`. The task also does not require the two pages' six nodes, in order, to equal `threads.json`'s nodes. That is the check that the paging fixtures match the single-page fixture. Fix: "the two pages together hold 2 unresolved threads, and their 6 nodes in order equal `threads.json`'s nodes".

### [NOTE] Walkthrough step 4 compares counts and paths only

The design's step 4 expects one entry per unresolved thread "with its path, URL and full comment text", and says to compare the entries with the pull request's page (design L482). The task's step 4 checks the count and paths against an independent query. That is a useful check, but it does not cover URLs or comment text. Fix: add the URL and the first comment's text to the comparison, or say the page comparison is manual.

### [NOTE] Tests beyond the success criteria: Task 13's runner tests and Task 29's BrokenPipe test

Task 13's own success criteria (L227) require only the four checks and pyright resolving the import. The test file `tests/test_replaying_runner.py` tests the double itself, and the GitHub and command tests already exercise its matching and exhaustion paths on every run. Task 29's BrokenPipe test (L456) is also outside the design's test criteria (design L430). D8 does describe that behavior, so keep the BrokenPipe test if it is cheap. Cut Task 13's test file, or mark it optional.

### [NOTE] Real runner's non-zero exit is not tested

D4's `HostError` for a non-zero exit depends on the real runner returning a non-zero `CommandResult` rather than raising. Task 12 asserts only on a successful run (L208). Fix: add a case with exit code 1 that checks `returncode`, `stdout` and `stderr` come back.

### [NOTE] The design says parse and render live in one module; its component table says a package

D6 says "the parse and render functions live in one module". The Component Structure note (design L116) makes `round_record` a package with one file per function. Task 9 (L159) follows the package reading. The conflict is in the design, but the task should say which reading it follows, or the design should be corrected.

### [NOTE] Modules and a function that the design does not list

`src/review_agent/logins.py` with `login_in` (L140) and `host/github_mapping.py` (L322) are not in the Component Structure. The design never names `login_in`; D3 says only that logins are compared lowercased. The task also never says whether `host/` needs an `__init__.py`, although `host/port` and `host/github_responses` are packages under it. These choices are reasonable, but add them to the design's table so the table remains the one list of modules.

### [NOTE] Granularity: Task 2 is too small to stand alone; Tasks 5 and 28 are large

Task 2 is nine empty subclasses with no test (L78–80). Fold it into Task 3, which shares its commit. Task 5 (L104–117) covers the path, two models with a validator, the loader with five error mappings, and the lookup. Split it into models-with-validator and loader-with-lookup. Task 28 (L429–439) mixes the logging formatter, the error boundary and the command; split it at the `report_errors()` boundary if it proves slow.

### [NOTE] Effort rating in the slice plan does not match the task count

The slice plan rates slice 100 at 2/5. The task file has 30 tasks in 17 commits. The design's scope (a process runner, a paged GraphQL client, a TOML validator, a round-record format, a report) supports that size, so the rating is probably low. The file itself is about 490 lines, under the 600-line split threshold in the file-naming conventions.

### [NOTE] Task 1 leaves two outputs unspecified

LICENSE takes the copyright holder from `git config user.name` (L61) but says nothing if that value is empty, which would produce a silent placeholder. The general rules call for an explicit failure. Also, `uv init` normally writes a `.python-version` file, and the task does not say whether to keep it (L54 names the command). Fix: say to stop if `user.name` is empty, and say whether `.python-version` stays.

### [NOTE] Frontmatter date is ahead of today

`dateUpdated: 20261123`, but today is 2026-11-22. Correct it the next time the file is updated.

### [NOTE] Function-size guidance conflicts between the general rules and the Python rules

L39 says functions "near 50" lines, which matches the general rules. `rules/python.md:37` says "max 20 lines preferred". The tasks follow 50. Pick one for this slice and say so.

### [PASS] Success criteria trace to tasks

Each functional, technical and integration criterion maps to a task with a matching test. The seven walkthrough steps map to Task 30 (steps 1–9 in the design, L444–504). The `grep` fixture check (L248), the mutation test (L236), the import test (L457) and the load test (L421) are each present.

### [PASS] Sequencing and test-with pattern

Each task uses only types created by earlier tasks, and no dependency cycles exist. Implementation tasks are followed by their tests (3→4, 5→6, 8/9→10, 11→12, 16→17, 18→19, 20→21, 22→23, 25→26, 28→29). The file contains no push or merge tasks, which `rules/git.md:51` reserves for Phase 7.

### [PASS] Lint and type configuration match the guide

Task 1's `select` list (L58) equals the baseline plus D1. Its `line-length` and `extend-exclude` match the baseline. The pyright block (L59) matches `rules/python.md:60–67`. No Python files, `pyproject.toml`, `src/` or `tests/` exist yet, so nothing existing conflicts with the new configuration.

### [PASS] Commit markers sit at tested points

There are 17 plain-line markers, each after a group of tasks whose four checks pass. Tasks 28 and 29 share the marker after Task 30, as L492 states. No marker is a checkbox.

### [PASS] Stated starting state matches the repository

The context summary's claims hold: `.gitignore` is one line, and no `pyproject.toml`, `src/`, `tests/` or Python files exist. The task file's `projectState` is accurate, and the repository has no `.github/` directory, LICENSE or README to collide with Task 1.

### Run Digest

- Response length: 20085 chars
- Response is newline-free: no
- Tool calls made: 23
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 24
- Tokens — prompt / cached / cache write / completion / reasoning: 892025 / 722479 / 169532 / 168843 / not computed
- Duration: 715.7 s
- Cost: $0.48 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 25
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 25
- Finding-shaped matches — surviving validation: 25
