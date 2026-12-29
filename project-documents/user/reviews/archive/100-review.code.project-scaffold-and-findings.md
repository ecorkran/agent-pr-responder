---
docType: review
layer: project
reviewType: code
slice: project-scaffold-and-findings
targetKind: slice
rulesSource: project
conventionsSource: none
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/100-slice.project-scaffold-and-findings.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261123
dateUpdated: 20261123
reviewedSha: 477ff81287a3d9b3e218822d6385077e83ae09a3
reviewedBlob: b9965b5c6993acf834a7b2196a66df76e2a422d9
reviewedBlobCurrent: true
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 25
injected: []
filesRead:
  - "src/review_agent/findings_report.py"
  - "src/review_agent/round_record/render.py"
  - "src/review_agent/round_record/parse.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/log_formatter.py"
  - "pyproject.toml"
  - "tests/test_cli_smoke.py"
  - "tests/test_findings.py"
  - "tests/test_cli.py"
  - "src/review_agent/review_state.py"
searches:
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "grep ^.{89,}$ in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep ^.{89,}$ in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep unanswered_findings|render_round_record|DETAILS_TAG|\\.ref\\b|pull_request\\.ref|ViewerResponse|read_comments in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {.github/**/*,pyproject.toml,ruff.toml,.pre-commit-config.yaml,.githooks/*,Makefile,project-documents/ai-project-guide/project-guides/lint/python/*} in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .github/** in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .* in /Users/manta/source/repos/manta/agent-kit"
  - "grep pre-commit|workflow|\\bCI\\b|ruff check in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - "grep \\bstate\\.ref\\b|\\.ref\\b in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep logger\\.exception in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config/load.py"
diffTruncated: false
effort: xhigh
turns: 26
promptTokens: 844594
cachedTokens: 706369
cacheWriteTokens: 138211
completionTokens: 65573
durationSeconds: 282.8
costUsd: 0.217389
costBasis: provider
squadronVersion: 0.24.38
categoriesNormalized: true
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "A multi-line round-record `reason` breaks the findings report layout"
    location: "src/review_agent/findings_report.py:92-93"
  - id: F002
    severity: concern
    category: type-contract-debt
    summary: "Misspelled keys in the round record silently take default values"
    location: "src/review_agent/round_record/round.py:16"
  - id: F003
    severity: concern
    category: architectural-decay
    summary: "The round-record format is defined in two modules"
    location: "src/review_agent/round_record/render.py:21"
  - id: F004
    severity: concern
    category: performance-resource
    summary: "A `gh` child keeps running after Ctrl-C"
    location: "src/review_agent/process/subprocess_runner.py:61-68"
  - id: F005
    severity: note
    category: error-handling-observability
    summary: "The formatter's \"one line\" claim is false, and user errors are logged and printed twice"
    location: "src/review_agent/log_formatter.py:15"
  - id: F006
    severity: note
    category: architectural-decay
    summary: "`ReviewState.ref` is set but never read"
    location: "src/review_agent/review_state.py:19"
  - id: F007
    severity: note
    category: architectural-decay
    summary: "Two exports have no production caller yet"
    location: "src/review_agent/findings/select.py#unanswered_findings"
  - id: F008
    severity: note
    category: type-contract-debt
    summary: "A test annotates its parameter `object` and suppresses the type error"
    location: "tests/test_cli.py:181"
  - id: F009
    severity: note
    category: test-debt
    summary: "The smoke test duplicates an existing help test"
    location: "tests/test_cli_smoke.py:6"
---

# Review: code — slice 100

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5
**Evidence:** 24 successful tool call(s) of 25 made; 145975 of 145975 diff characters reached the model

## Findings

### [CONCERN] A multi-line round-record `reason` breaks the findings report layout

`_round_line` appends `reason` through `escape()`. That function normalises `\r\n` and `\r` to `\n` but keeps `\n` (`terminal_escape.py` escapes only the listed ranges, and U+000A is not one). A reason with a line break therefore prints as several lines. The continuation lines are not indented or labelled, so they can look like header or round lines. The `reason` is free text written by the worker, and the test fixture `FENCE_REASON` in `tests/test_round_record.py` shows that multi-line reasons are expected. The report test covers only the single-line reason `stuck` (`tests/test_findings_report.py::test_round_record_one_line_per_round`). Fix: escape or indent newlines in `reason` and add a report test with a multi-line reason.

### [CONCERN] Misspelled keys in the round record silently take default values

`Round` and `RoundRecord` both set `extra="ignore"` (`round.py:16`, `round_record.py:15`). Every field except `number`, `state`, `head_before`, `started_at`, `schema_version` and `rounds` is optional. A misspelled key therefore loads without error and falls back to its default. `"verdict"` in place of `"verdicts"` gives `verdicts == {}`, and `findings` then prints `fixed 0, rejected 0, needs_person 0` as if nothing was decided. A misspelled `"reason"` silently drops the reason. The `schema_version` gate does not catch this, because version 1 is the only version. The project rules say never to use silent fallback values. Fix: use `extra="forbid"` and rely on `schema_version` for forward compatibility, or make the fields the state machine needs required. `test_unknown_key_parses` asserts the current behaviour and would need to change with it. The `RoundRecord` docstring also says "oldest first" (`round_record.py:13`), but nothing checks order or that `number` values are unique.

### [CONCERN] The round-record format is defined in two modules

`render.py` writes the literal `"<details>"` (line 21) and the fence strings `"```json"` and `"```"` (lines 24, 26). `parse.py` finds the block with `DETAILS_TAG` (line 17) and the regex `_FENCED_BLOCK` (lines 18-20). The project rule says a comparison value is defined once and referenced everywhere. Changing `DETAILS_TAG` alone would make `find` miss the block, and only the round-trip test would catch it. Verdict counts are also built twice: `_summary_line` (`render.py:36-37`) uses insertion order and skips zero counts, while `_round_line` (`findings_report.py:84-85`) uses enum order and shows zeros, so one record gets two count formats. Fix: define the tag and fence strings once beside the parser, have the writer use them, and use one helper for verdict counts.

### [CONCERN] A `gh` child keeps running after Ctrl-C

`SubprocessCommandRunner.run` starts the child with `start_new_session=True` (line 44), which moves it out of the terminal's foreground process group. `_communicate` handles only `subprocess.TimeoutExpired` (lines 61-68). If the user presses Ctrl-C while `communicate` waits, `KeyboardInterrupt` leaves `run` without killing anything. `_kill_and_reap` runs only on timeout, and no code in `cli.py` catches the interrupt. The impact is bounded, because `gh api` is short-lived and exits on SIGPIPE once the CLI closes its read end. A cancelled run can still leave a live `gh` making requests. Fix: wrap the `communicate` call so that any exception other than normal completion kills the process group before it propagates.

### [NOTE] The formatter's "one line" claim is false, and user errors are logged and printed twice

`OneLineFormatter`'s docstring says it writes one line, but `escape_control_characters` keeps `\n`, so a message containing a line break prints as several lines. No current log call passes such text, so this is latent. Separately, the `logger.exception` calls in `config/load.py#load_config` (lines 32, 37, 42) record a traceback that this formatter then drops. Each bad configuration therefore prints two stderr lines with the same content: `review_agent.config.load: cannot read ...`, then `error: cannot read configuration ...` from `cli.py:64`. `test_each_invocation_logs_once` locks this in. Consider escaping newlines in the formatter, and drop the duplicate log for expected user errors.

### [NOTE] `ReviewState.ref` is set but never read

`ReviewState.ref` is assigned at `review_state.py:45`. A search of `src` finds no read of `.ref`. The only reads are in tests, and they read `PullRequest.ref`, not `ReviewState.ref`. Remove the field until a consumer exists.

### [NOTE] Two exports have no production caller yet

`unanswered_findings` (`select.py:38`, re-exported from `findings/__init__.py`) and `render_round_record` (`round_record/render.py:12`) have no caller in `src`. Only tests use them. The slice design assigns them to slices 101 and 102, so this matches the plan. It is acceptable only if those slices follow directly.

### [NOTE] A test annotates its parameter `object` and suppresses the type error

`test_no_raw_escape_or_traceback` types `viewer_result` as `object` (line 181), then suppresses the resulting error with `# pyright: ignore[reportArgumentType]` (line 183). Both parametrised values are already `CommandResult`, so the annotation should say `CommandResult`. That removes the need for the suppression, and strict pyright then checks the test.

### [NOTE] The smoke test duplicates an existing help test

`test_help_exits_zero` repeats `tests/test_cli.py#test_help_lists_findings`, which already checks the exit code and that `findings` is listed. Keep one of the two.

### Run Digest

- Response length: 8765 chars
- Response is newline-free: no
- Tool calls made: 25
- Tool calls failed: 1
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 26
- Tokens — prompt / cached / cache write / completion / reasoning: 844594 / 706369 / 138211 / 65573 / not computed
- Duration: 282.8 s
- Cost: $0.22 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 9
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 9
- Finding-shaped matches — surviving validation: 9

### Raw Response

I'll check the repo state and confirm the changed files exist on the branch before reading them.
Bash is disabled in this session, so I can't run git, ruff, or pyright. I'll verify by reading the files and searching them. Next I'm reading the modules where I expect the main risks, plus a scan for lines over 88 characters.
The findings report confirms that `reason` is emitted unescaped for newlines. The round-record render module hardcodes the `<details>` tag and fence literals that `parse.py` also defines. No source line exceeds 88 characters. Next I'm checking the subprocess runner, the CI and config files, and whether the "unused" exports are actually used.
The earlier review file in `project-documents/user/reviews/` already lists some of the same items, so I'll treat those as known and check whether they still apply. Next I'm checking the project config, CI presence, and the `ruff`/`pyright` settings the rules require.
The `pyproject.toml` config is sound: strict pyright covers tests, `ruff` selects `D1`, `BLE`, and `B`, and the line-length rule is set. No `.github/` directory exists in the repo. I'll check whether the slice spec defers CI and pre-commit setup, and read the test file lines I need to cite.
The slice spec defers CI and the pre-commit hook to slice 106, so their absence is not a finding here. Last, I'm confirming the exact line for `ReviewState.ref` and the `logger.exception` sites I plan to cite.
## Summary

Verdict: **CONCERNS**

Four findings need attention: the multi-line `reason` breaks the findings report layout, the round record silently defaults misspelled keys, the round-record format is spelled out in two modules, and a `gh` child keeps running after Ctrl-C. Findings 3, 6 and 7 are also still open from the earlier review in `project-documents/user/reviews/100-review.code.project-scaffold-and-findings.md`.

Limits: Bash is disabled in this session, so I could not confirm the checkout matches the branch, run `pytest`, `ruff`, or `pyright`, or check the diff against git. I read the working-tree files behind each finding. A search for source lines over 88 characters found none. The source files I read and cite are `findings_report.py`, `round_record/{render,parse,round,round_record}.py`, `process/subprocess_runner.py`, `log_formatter.py`, `review_state.py`, `cli.py`, and `config/load.py`. The tests I cite are `test_cli.py`, `test_cli_smoke.py`, and `test_findings.py`.

## Findings

### [CONCERN] A multi-line round-record `reason` breaks the findings report layout
category: correctness
location: src/review_agent/findings_report.py:92-93
`_round_line` appends `reason` through `escape()`. That function normalises `\r\n` and `\r` to `\n` but keeps `\n` (`terminal_escape.py` escapes only the listed ranges, and U+000A is not one). A reason with a line break therefore prints as several lines. The continuation lines are not indented or labelled, so they can look like header or round lines. The `reason` is free text written by the worker, and the test fixture `FENCE_REASON` in `tests/test_round_record.py` shows that multi-line reasons are expected. The report test covers only the single-line reason `stuck` (`tests/test_findings_report.py::test_round_record_one_line_per_round`). Fix: escape or indent newlines in `reason` and add a report test with a multi-line reason.

### [CONCERN] Misspelled keys in the round record silently take default values
category: type-contract-debt
location: src/review_agent/round_record/round.py:16
`Round` and `RoundRecord` both set `extra="ignore"` (`round.py:16`, `round_record.py:15`). Every field except `number`, `state`, `head_before`, `started_at`, `schema_version` and `rounds` is optional. A misspelled key therefore loads without error and falls back to its default. `"verdict"` in place of `"verdicts"` gives `verdicts == {}`, and `findings` then prints `fixed 0, rejected 0, needs_person 0` as if nothing was decided. A misspelled `"reason"` silently drops the reason. The `schema_version` gate does not catch this, because version 1 is the only version. The project rules say never to use silent fallback values. Fix: use `extra="forbid"` and rely on `schema_version` for forward compatibility, or make the fields the state machine needs required. `test_unknown_key_parses` asserts the current behaviour and would need to change with it. The `RoundRecord` docstring also says "oldest first" (`round_record.py:13`), but nothing checks order or that `number` values are unique.

### [CONCERN] The round-record format is defined in two modules
category: architectural-decay
location: src/review_agent/round_record/render.py:21
`render.py` writes the literal `"<details>"` (line 21) and the fence strings `"```json"` and `"```"` (lines 24, 26). `parse.py` finds the block with `DETAILS_TAG` (line 17) and the regex `_FENCED_BLOCK` (lines 18-20). The project rule says a comparison value is defined once and referenced everywhere. Changing `DETAILS_TAG` alone would make `find` miss the block, and only the round-trip test would catch it. Verdict counts are also built twice: `_summary_line` (`render.py:36-37`) uses insertion order and skips zero counts, while `_round_line` (`findings_report.py:84-85`) uses enum order and shows zeros, so one record gets two count formats. Fix: define the tag and fence strings once beside the parser, have the writer use them, and use one helper for verdict counts.

### [CONCERN] A `gh` child keeps running after Ctrl-C
category: performance-resource
location: src/review_agent/process/subprocess_runner.py:61-68
`SubprocessCommandRunner.run` starts the child with `start_new_session=True` (line 44), which moves it out of the terminal's foreground process group. `_communicate` handles only `subprocess.TimeoutExpired` (lines 61-68). If the user presses Ctrl-C while `communicate` waits, `KeyboardInterrupt` leaves `run` without killing anything. `_kill_and_reap` runs only on timeout, and no code in `cli.py` catches the interrupt. The impact is bounded, because `gh api` is short-lived and exits on SIGPIPE once the CLI closes its read end. A cancelled run can still leave a live `gh` making requests. Fix: wrap the `communicate` call so that any exception other than normal completion kills the process group before it propagates.

### [NOTE] The formatter's "one line" claim is false, and user errors are logged and printed twice
category: error-handling-observability
location: src/review_agent/log_formatter.py:15
`OneLineFormatter`'s docstring says it writes one line, but `escape_control_characters` keeps `\n`, so a message containing a line break prints as several lines. No current log call passes such text, so this is latent. Separately, the `logger.exception` calls in `config/load.py#load_config` (lines 32, 37, 42) record a traceback that this formatter then drops. Each bad configuration therefore prints two stderr lines with the same content: `review_agent.config.load: cannot read ...`, then `error: cannot read configuration ...` from `cli.py:64`. `test_each_invocation_logs_once` locks this in. Consider escaping newlines in the formatter, and drop the duplicate log for expected user errors.

### [NOTE] `ReviewState.ref` is set but never read
category: architectural-decay
location: src/review_agent/review_state.py:19
`ReviewState.ref` is assigned at `review_state.py:45`. A search of `src` finds no read of `.ref`. The only reads are in tests, and they read `PullRequest.ref`, not `ReviewState.ref`. Remove the field until a consumer exists.

### [NOTE] Two exports have no production caller yet
category: architectural-decay
location: src/review_agent/findings/select.py#unanswered_findings
`unanswered_findings` (`select.py:38`, re-exported from `findings/__init__.py`) and `render_round_record` (`round_record/render.py:12`) have no caller in `src`. Only tests use them. The slice design assigns them to slices 101 and 102, so this matches the plan. It is acceptable only if those slices follow directly.

### [NOTE] A test annotates its parameter `object` and suppresses the type error
category: type-contract-debt
location: tests/test_cli.py:181
`test_no_raw_escape_or_traceback` types `viewer_result` as `object` (line 181), then suppresses the resulting error with `# pyright: ignore[reportArgumentType]` (line 183). Both parametrised values are already `CommandResult`, so the annotation should say `CommandResult`. That removes the need for the suppression, and strict pyright then checks the test.

### [NOTE] The smoke test duplicates an existing help test
category: test-debt
location: tests/test_cli_smoke.py:6
`test_help_exits_zero` repeats `tests/test_cli.py#test_help_lists_findings`, which already checks the exit code and that `findings` is listed. Keep one of the two.
