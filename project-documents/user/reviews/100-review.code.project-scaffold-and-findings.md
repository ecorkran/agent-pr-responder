---
docType: review
layer: project
reviewType: code
slice: project-scaffold-and-findings
targetKind: slice
rulesSource: project
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/100-slice.project-scaffold-and-findings.md
aiModel: haiku-line-pass
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261124
dateUpdated: 20261124
reviewedSha: 6b235927e53b1dcd4331d4f82bd127a357391a84
reviewedBlob: b9965b5c6993acf834a7b2196a66df76e2a422d9
reviewedBlobCurrent: true
injected: []
filesRead:
  - "src/review_agent/cli.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/findings_report.py"
  - "src/review_agent/round_record/find.py"
  - "pyproject.toml"
  - "src/review_agent/config/config.py"
  - "src/review_agent/round_record/render.py"
  - "tests/test_cli.py"
  - "tests/test_findings.py"
  - "src/review_agent/target.py"
searches:
  - "list_files src/review_agent/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep details|DETAILS_TAG in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep pyright: ignore in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep unanswered_findings|\\.ref\\b|review_submitted_at in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep ^.{89,}$ in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep ^.{89,}$ in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def test_help|--help in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep _summary_line|Counter\\( in /Users/manta/source/repos/manta/agent-kit/src"
turns: 23
promptTokens: 782663
cachedTokens: 548599
cacheWriteTokens: 234050
completionTokens: 103363
durationSeconds: 546.4
costUsd: 0.248777
squadronVersion: 0.24.38
findings:
  - id: F001
    severity: concern
    category: consistency-rot
    summary: "Renderer hardcodes `<details>` instead of using the parser's constant"
    location: "src/review_agent/round_record/render.py:21"
  - id: F002
    severity: concern
    category: error-handling-observability
    summary: "Config errors quote lowercased keys that are not in the user's file"
    location: "src/review_agent/config/config.py:39"
  - id: F003
    severity: concern
    category: type-contract-debt
    summary: "Strict-pyright errors suppressed in tests by loosening types"
    location: "tests/test_cli.py:181"
  - id: F004
    severity: concern
    category: correctness
    summary: "Config errors name a lowercased key the user did not write"
    location: "src/review_agent/config/config.py#_check_keys"
  - id: F005
    severity: note
    category: test-debt
    summary: "`test_cli_smoke.py` duplicates a test in `test_cli.py`"
    location: "tests/test_cli_smoke.py:6"
  - id: F006
    severity: note
    category: performance-resource
    summary: "Child-process cleanup is bounded only on the timeout path"
    location: "src/review_agent/process/subprocess_runner.py:84"
  - id: F007
    severity: note
    category: correctness
    summary: "URL parser accepts stray text glued to the PR number"
    location: "src/review_agent/target.py:14-15"
  - id: F008
    severity: note
    category: architectural-decay
    summary: "`unanswered_findings` is exported but no product code calls it"
    location: "src/review_agent/findings/select.py:38"
  - id: F009
    severity: pass
    category: security-hygiene
    summary: "Subprocess and gh argv are built without a shell and cannot take options from input"
    location: "src/review_agent/host/github.py#build_argv"
  - id: F010
    severity: pass
    category: security-hygiene
    summary: "Terminal escaping covers the dangerous ranges and is applied at each print site"
    location: "src/review_agent/terminal_escape.py#escape_control_characters"
  - id: F011
    severity: pass
    category: error-handling-observability
    summary: "Every try/except matches one of the project's allowed forms"
    location: "src/review_agent/round_record/find.py:31-35"
  - id: F012
    severity: note
    category: architectural-decay
    summary: "Duplicated test helpers and a redundant smoke test"
    location: "tests/test_cli_smoke.py"
  - id: F013
    severity: note
    category: documentation-drift
    summary: "Source docstring refers to a future planning slice"
    location: "src/review_agent/review_state.py"
  - id: F014
    severity: note
    category: consistency-rot
    summary: "Verdict ordering differs between the round-record summary and the report"
    location: "src/review_agent/round_record/render.py#_summary_line"
  - id: F015
    severity: note
    category: performance-resource
    summary: "Pipe-reap path can block without a timeout"
    location: "src/review_agent/process/subprocess_runner.py#_kill_and_reap"
  - id: F016
    severity: note
    category: performance-resource
    summary: "Broken-pipe handler leaks file descriptors"
    location: "src/review_agent/cli.py#report_errors"
  - id: F017
    severity: note
    category: test-debt
    summary: "Test relies on CPython refcounting to flush the pid file"
    location: "tests/test_process.py#test_timeout_kills_the_process_group"
  - id: F018
    severity: note
    category: test-debt
    summary: "Wall-clock bounds in load tests may flake on shared CI"
    location: "tests/load/test_github_paging_load.py"
---

# Review: code — slice 100

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 10 findings | $0.2146 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 8 findings | $0.0342 |

## Findings

### [CONCERN] Renderer hardcodes `<details>` instead of using the parser's constant

`parse.py:17` defines `DETAILS_TAG = "<details>"`, and the parser uses it at lines 31 and 35 to locate the record. `render.py` writes the same tag as a literal at line 21, and `</details>` at line 28. The writer and reader hold the tag in two places, which the project rules forbid ("Never scatter comparison values across code"). Changing `DETAILS_TAG` would break the round trip. `test_render_then_parse_round_trips` would catch that, but only after the edit. Use the constant in `render.py` and define the closing tag next to it.

Reviewer: haiku-xhigh

### [CONCERN] Config errors quote lowercased keys that are not in the user's file

`_check_keys` stores each section under `key_text.lower()` at line 39 and returns that dict. Pydantic builds its error locations from the returned keys. A file containing `[repositories."GitHub.com/Astral-SH/uv"]` with an unknown key therefore reports `repositories."github.com/astral-sh/uv".model: Extra inputs are not permitted`, and that string does not appear in the file. The duplicate-key message at lines 36–37 keeps the original spelling, so the two errors disagree. Keep the original key for messages and lowercase it only for lookup. `test_invalid_file_names_path_and_key` uses only lowercase keys, so it does not catch this.

Reviewer: haiku-xhigh

### [CONCERN] Strict-pyright errors suppressed in tests by loosening types

`test_no_raw_escape_or_traceback` types `viewer_result` as `object` and then suppresses the resulting error at line 183 with `# pyright: ignore[reportArgumentType]`. The values are already `CommandResult`, so the annotation should say that and no suppression is needed. `tests/test_findings.py:22` does the same with `**changes: object` in `thread()`, suppressed at line 32. `pyproject.toml:40-42` puts `tests` under strict pyright so that test bugs cannot hide, and these suppressions defeat that.

Reviewer: haiku-xhigh

### [CONCERN] Config errors name a lowercased key the user did not write

`_check_keys` lowercases each repository key before Pydantic validates the section, so validation errors use the lowercased key. A user who wrote `[repositories."GitHub.com/Astral-SH/uv"]` with a typo in `reviewers` or an unknown key gets an error that names `repositories."github.com/astral-sh/uv"`, which does not appear in their file. `_describe` in `config/load.py` then reports that lowercased location. The tests only use lowercase keys (`github.com/a/b`), so they would not catch this. The validator should keep the original spelling for error locations, or the error text should say the key is matched case-insensitively.

Reviewer: haiku

### [NOTE] `test_cli_smoke.py` duplicates a test in `test_cli.py`

`test_help_exits_zero` runs `--help` and checks exit 0. `tests/test_cli.py:198` (`test_help_lists_findings`) runs the same invocation, checks exit 0, and also checks that `findings` appears in the output. The smoke test adds no coverage and can be deleted.

Reviewer: haiku-xhigh

### [NOTE] Child-process cleanup is bounded only on the timeout path

`_kill_and_reap` bounds its reap with `REAP_TIMEOUT_SECONDS`, but the fallback at line 84 calls `child.wait()` with no timeout. A leader that survives SIGKILL would hang the CLI. Separately, `run()` has no cleanup for exceptions other than `TimeoutExpired`. Because `start_new_session=True` (line 44) takes `gh` out of the terminal's process group, Ctrl-C ends review-agent but leaves `gh` running. The 60-second bound keeps the impact small. Bound the wait, and consider a `try/finally` that kills the group on any exit before `communicate` returns.

Reviewer: haiku-xhigh

### [NOTE] URL parser accepts stray text glued to the PR number

The suffix `(?:[^0-9].*)?` accepts any non-digit after the number, so `https://github.com/cli/cli/pull/15081abc` parses as PR 15081. The tests cover only separators (`/`, `?`, `#`, `.`) and never this case. Requiring a separator or end of string would reject malformed URLs instead of silently accepting them. Impact is low because the parsed number matches the digits the user typed.

Reviewer: haiku-xhigh

### [NOTE] `unanswered_findings` is exported but no product code calls it

Only the package export (`findings/__init__.py:6`) and tests reference it. `findings` never calls it, and `ReviewState.ref` in `review_state.py` is set but never read in `src`. This may be the slice-101 interface, in which case a comment saying so would prevent a future reviewer from deleting it. Otherwise, remove it until it is needed.

Reviewer: haiku-xhigh

### [PASS] Subprocess and gh argv are built without a shell and cannot take options from input

Commands run as argv lists with `stdin=DEVNULL` and no shell (`subprocess_runner.py:37-45`). The host regex rejects a leading `-` (`target.py:11`). Owner and repository values are passed as `-f key=value` pairs, so a leading dash there is a value, not an option. Integers use `-F`. The query texts are constants, and the only interpolated value is the integer `THREAD_COMMENTS_LIMIT`.

Reviewer: haiku-xhigh

### [PASS] Terminal escaping covers the dangerous ranges and is applied at each print site

The escaped ranges include C0 and C1 controls, bidi embeddings, overrides and isolates, line and paragraph separators, and lone surrogates, and `tests/test_escape.py` checks each range end. I checked every host-derived value that `findings_report.py` prints (URL, title, login, head ref and SHA, path, thread ID, reviewer list, body, round-record reason and error) and each goes through `escape`. The `error:` line in `cli.py:64` is escaped too.

Reviewer: haiku-xhigh

### [PASS] Every try/except matches one of the project's allowed forms

Each try block that re-raises logs with `logger.exception` first (`config/load.py:29-45`, `host/github.py:149-156` and `190-197`, `process/subprocess_runner.py:37-48`, `61-68`, `76-84`, `89-93`). The `RoundRecordError` at `find.py:31-35` is handled without re-raising, and a comment explains why. The `cli.py` `report_errors` boundary is the documented process-level handler. I found no bare or blanket `except`.

Reviewer: haiku-xhigh

### [NOTE] Duplicated test helpers and a redundant smoke test

`test_cli_smoke.py::test_help_exits_zero` duplicates `test_cli.py::test_help_lists_findings`. The `CONFIG` string and config-file writer are also repeated in `tests/test_cli.py` (`write_config`) and `tests/test_review_state.py` (`config_file`), and `tests/test_config.py` has a third variant. A shared fixture or support helper would keep one definition of the config format.

Reviewer: haiku

### [NOTE] Source docstring refers to a future planning slice

The module docstring says "Everything `findings` and slice 101's `respond` read about a pull request." Planning slice numbers do not belong in source docs. Describe the shared read in terms of what it provides, and keep the slice reference in the planning documents.

Reviewer: haiku

### [NOTE] Verdict ordering differs between the round-record summary and the report

`_summary_line` lists verdict counts in insertion order and omits zero counts. `findings_report.py#_round_line` lists every `Verdict` in enum order, including zeros. The same round can therefore read differently in the embedded summary and in `findings` output. A single helper, or a shared ordering, would make the two match.

Reviewer: haiku

### [NOTE] Pipe-reap path can block without a timeout

After `SIGKILL` and closing the pipes on timeout, `_kill_and_reap` calls `child.wait()` with no timeout. The comment says a process in another session holds the pipes, so that case is handled. If the direct child itself survives the kill, for example in uninterruptible sleep, this call blocks the caller indefinitely. A bounded wait that logs and continues would be safer, since `REAP_TIMEOUT_SECONDS` is already defined.

Reviewer: haiku

### [NOTE] Broken-pipe handler leaks file descriptors

The `BrokenPipeError` branch opens `os.devnull` twice: once as a raw fd that is never closed after `dup2`, and once as `sys.stdout`. Both are kept for the life of the process. This is harmless in a short-lived CLI, but the raw fd can be closed after `dup2`, and the replacement stream's lifetime should be intentional.

Reviewer: haiku

### [NOTE] Test relies on CPython refcounting to flush the pid file

The child writes its grandchild pid with `open(...).write(...)` and never closes the file. The data reaches disk only because CPython closes the temporary object immediately. The test would hang or fail on an interpreter without that behaviour. Using a `with` block in the child code would make the test independent of interpreter internals.

Reviewer: haiku

### [NOTE] Wall-clock bounds in load tests may flake on shared CI

The paging load test asserts `elapsed < 2.0` seconds for replayed data. On a loaded CI runner this bound can fail without any regression. Either gate the timing assertion separately from functional checks, or document the expected host so the bound means something.

Reviewer: haiku

### Run Digest

- Response length: 9453 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 23
- Tokens — prompt / cached / cache write / completion / reasoning: 782663 / 548599 / 234050 / 103363 / not computed
- Duration: 546.4 s
- Cost: $0.25
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
