---
docType: review
layer: project
reviewType: code
slice: notice-reviews
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/103-slice.notice-reviews.md
aiModel: haiku-line-pass
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: fb672e69eb592abf96ca7c2d782b5424e0783ca3
reviewedBlob: 9024a9835e7ae1c92d6e7de994a0b8ba29889fc7
reviewedBlobCurrent: true
injected: []
filesRead:
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/watch/watch_loop.py"
  - "src/review_agent/watch/decide_watch.py"
  - "src/review_agent/round/check_unattended_round.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/round/hand_off.py"
  - "src/review_agent/round/written_round.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/round/write_round.py"
  - "src/review_agent/round/answered_review.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/cli.py"
  - "tests/support/config_text.py"
  - "src/review_agent/review_state.py"
  - "tests/test_decide_watch_after_run.py"
  - "tests/test_file_operations.py"
  - "tests/test_workspace_read_only.py"
  - "src/review_agent/process/subprocess_runner.py"
searches:
  - "grep head_after in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep strftime|%Y-%m-%dT|TIME_FORMAT in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files **/open-pull-requests-page-*.json in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/slice*103* in /Users/manta/source/repos/manta/agent-kit"
  - "grep class SubmittedReview|submitted_at in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/port"
  - "grep ^PAGE_SIZE|^class (ReviewAgentError|HostError|TargetError|ConfigError|RoundRefusedError|WorkspaceError|HostWriteError|RepositoryNotConfiguredError)\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep ^def (result|failing_runner|load_fixture)\\b|^class (ExpectedCall|ReplayingCommandRunner)\\b|def assert_all_called|^from .* import .*\\bresult\\b in /Users/manta/source/repos/manta/agent-kit/tests/support"
  - "grep crashed_round_age_seconds|round_limit|poll_seconds|\\[watch\\] in /Users/manta/source/repos/manta/agent-kit"
  - "grep pythonVersion|typeCheckingMode|\\[tool.ruff|extend-select|requires-python in /Users/manta/source/repos/manta/agent-kit"
  - "grep head_after|head after|hand-off|handed|D2|D6|poll_seconds|\\[watch\\] in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/103-slice.notice-reviews.md"
  - "grep crashed_round_age_seconds|round_limit|\\[repositories in /Users/manta/source/repos/manta/agent-kit"
  - "grep round_limit|crashed_round_age_seconds in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config/repository_config.py"
  - "grep \\{\\} if |\\[\\] if  in /Users/manta/source/repos/manta/agent-kit"
  - "grep . in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github.py"
  - "grep temporary_clone|marker|def read_round_context in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep from tests\\.support\\.run_stage import|REVIEWER|REVIEW_ID in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files **/*.{yml,yaml} in /Users/manta/source/repos/manta/agent-kit/.github"
  - "grep load|pytest|runs-on|container|image in /Users/manta/source/repos/manta/agent-kit"
  - "grep testpaths|markers|load|addopts|\\[tool.pytest in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep def run|except|raise|class |TimeoutExpired|OSError|FileNotFoundError in /Users/manta/source/repos/manta/agent-kit/src/review_agent/process.py"
  - "list_files src/review_agent/process* in /Users/manta/source/repos/manta/agent-kit"
  - "grep class SubprocessCommandRunner|class CommandRunner|GH_ENV_OVERRIDES = in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep ^class (CommandStartError|CommandTimedOutError|CommandDirectoryError|CommandOutputError)\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent/errors.py"
turns: 53
promptTokens: 2632342
cachedTokens: 2359129
cacheWriteTokens: 273177
completionTokens: 100146
durationSeconds: 428.9
costUsd: 0.448048
runId: run-20261201-p6-005fa949
squadronVersion: 0.24.45
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "Removed `READ_CALL` import from `github.py` may leave other uses undefined"
    location: "src/review_agent/host/github.py"
  - id: F002
    severity: concern
    category: correctness
    summary: "Crashed-round close may record an unrelated human push as the round's `head_after`"
    location: "src/review_agent/round/short_runs.py#close_crashed_round"
  - id: F003
    severity: note
    category: documentation-drift
    summary: "`head_after` is documented as \"once pushed\", but a crash close sets it without a push"
    location: "src/review_agent/round/short_runs.py:30-31"
  - id: F004
    severity: note
    category: architectural-decay
    summary: "`watch()` takes the configuration path a second time"
    location: "src/review_agent/watch/watch_loop.py:18-24"
  - id: F005
    severity: note
    category: performance-resource
    summary: "Each pull request costs its own viewer lookup on every poll"
    location: "src/review_agent/watch/watcher.py:127-132"
  - id: F006
    severity: note
    category: test-debt
    summary: "`test_next_decision_is_no_round` derives the expected failure from the parameter's identity"
    location: "tests/test_decide_watch_after_run.py:76"
  - id: F007
    severity: note
    category: test-debt
    summary: "The D6 file-mode tests skip entirely under root"
    location: "tests/test_file_operations.py:12"
  - id: F008
    severity: note
    category: test-debt
    summary: "The watcher's poll has no load test; only the listing parse does"
    location: "src/review_agent/watch/watcher.py#Watcher.poll"
  - id: F009
    severity: pass
    category: error-handling-observability
    summary: "Per-host and per-pull-request handlers are the documented process boundary"
    location: "src/review_agent/watch/watcher.py#Watcher._attend"
  - id: F010
    severity: pass
    category: correctness
    summary: "Repository lookup is case-consistent with the configuration keys"
    location: "src/review_agent/config/load.py:65-67"
  - id: F011
    severity: pass
    category: correctness
    summary: "`remove_tree` retry walks top-down without following symlinks in a static tree"
    location: "src/review_agent/workspace/file_operations.py#_restore_owner_permissions"
  - id: F012
    severity: note
    category: error-handling-observability
    summary: "Production code uses `assert` to enforce an invariant"
    location: "src/review_agent/watch/decide_watch.py#decide_watch"
  - id: F013
    severity: note
    category: type-contract-debt
    summary: "Single-argument `Generator[None]` requires Python 3.13 or later"
    location: "tests/conftest.py#restored_sigterm"
---

# Review: code — slice 103

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 10 findings | $0.4197 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 5 findings | $0.0283 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | documentation-drift | CONCERN | src/review_agent/round/run_round.py:57-59 | `run_round` docstring says "never after a hand-off", but only a last-round hand-off refuses |
| haiku | test-debt | CONCERN | tests/test_watch_loop.py\#test_sigterm_while_the_worker_runs_records_nothing | SIGTERM test overwrites the scripted answer step, so the worker never answers |

## Findings

### [CONCERN] Removed `READ_CALL` import from `github.py` may leave other uses undefined

The diff drops `READ_CALL` from the `call_kind` import in `github.py` and routes `_read` through `read_call`. Only that one call site is shown. If any other method in `github.py` still references `READ_CALL`, the module raises `NameError` at call time. Search the file for `READ_CALL` before merging. This is unverified.

Reviewer: haiku

### [CONCERN] Crashed-round close may record an unrelated human push as the round's `head_after`

`close_crashed_round` sets `head_after` to the current head whenever it differs from `head_before`. A round that crashed before pushing, followed by a person pushing to the branch, will now be recorded as if the round produced that commit. The docstring's justification covers only a run killed after its own push. If the design accepts this attribution, the docstring should say so. Otherwise the condition needs to distinguish the two cases.

Reviewer: haiku

### [NOTE] `head_after` is documented as "once pushed", but a crash close sets it without a push

`close_crashed_round` sets `head_after` to the head at closing whenever it differs from `head_before`. That can be a commit a person pushed after the kill. `WrittenRound` (src/review_agent/round/written_round.py:18-19) and `write_round._push` (line 140) describe `head_after` as the commit the round pushed. The slice document accepts this in D5, and `findings_report.py:87` prints the value. No decision in `src` reads `head_after`, so the effect stays in the record and the report. Add a sentence to the `WrittenRound` docstring that a crash close records the head it found.

Reviewer: haiku-xhigh

### [NOTE] `watch()` takes the configuration path a second time

`Watcher` already holds the path (`self._config_path`, src/review_agent/watch/watcher.py:48). `watch` takes it again for the startup check. The two can disagree if a caller passes different paths. `cli.watch_command` (src/review_agent/cli.py:157-167) passes the same value, so nothing is broken today. Have `watch` use the watcher's own path, or move the startup load onto `Watcher`, so there is one source.

Reviewer: haiku-xhigh

### [NOTE] Each pull request costs its own viewer lookup on every poll

`_examine` calls `read_round_context`, which calls `host.identify_operator` for every pull request (src/review_agent/review_state.py:35). The answer depends only on the host. With N pull requests on one host, a poll makes N identical viewer queries. The slice document accepts the per-pull-request cost, so this is a known trade-off. Caching the operator for one poll would remove the repeats.

Reviewer: haiku-xhigh

### [NOTE] `test_next_decision_is_no_round` derives the expected failure from the parameter's identity

`assert (run.failure is not None) == (prepare is worker_failure)` ties the expectation to which function was passed. A new case that carries a failure would pass this line only if the reader remembers to update it. Put the expected failure flag in the parametrize table next to `state`.

Reviewer: haiku-xhigh

### [NOTE] The D6 file-mode tests skip entirely under root

`pytestmark` skips every `remove_tree` test when `os.geteuid() == 0`, and `tests/test_workspace_read_only.py:15` does the same. As root, `chmod` does not block removal, so the read-only path is not exercised. This repository has no `.github` directory, so I could not check whether CI runs as root or in the slice 105 container. If it does, the D6 fix has no coverage in that run. Run these tests in CI as a non-root user, or make the skip visible in CI output.

Reviewer: haiku-xhigh

### [NOTE] The watcher's poll has no load test; only the listing parse does

`tests/load/test_open_pull_requests_load.py` times the listing parse for 1,000 URLs and asserts a bound. `Watcher.poll` makes three to four host reads per pull request on every poll. None of that is timed. The project's load-test rule covers network paths, and this poll loop is new in the slice. A load test with a fake host over several pull requests would assert a bound on the poll's reads. I could not confirm that CI gates the load tier, because the repo has no CI configuration I could read.

Reviewer: haiku-xhigh

### [PASS] Per-host and per-pull-request handlers are the documented process boundary

`_list_hosts` (lines 90-98) and `_attend` (lines 117-121) catch `ReviewAgentError`, log with `logger.exception`, and mark the poll failed rather than re-raising, as D4 describes. Every command error derives from `ReviewAgentError` (src/review_agent/errors.py:38-50), and the runner raises them for start failures and timeouts (src/review_agent/process/subprocess_runner.py:85-87, 124-126). A failed `gh` call is therefore caught here, while a `KeyboardInterrupt` or a programming error still ends the process. Both handlers have a comment saying why.

Reviewer: haiku-xhigh

### [PASS] Repository lookup is case-consistent with the configuration keys

`repository_key` lowercases the written `host/owner/name`, as `Config._lowercase_keys` does (src/review_agent/config/config.py:49-54). `lookup_repository`, `Watcher.poll` (watcher.py:79) and `_forget_unlisted` therefore agree on the key. `tests/test_watcher.py::test_a_key_in_another_letter_case_is_examined` and `tests/test_config.py::test_lookup_finds_a_section_written_in_another_case` cover mixed case.

Reviewer: haiku-xhigh

### [PASS] `remove_tree` retry walks top-down without following symlinks in a static tree

The walk sets owner permissions on a directory before it lists it (lines 60-70). It collects only entries that are real directories (`follow_symlinks=False`), and `remove_tree` checks the root is not a symlink before calling it. `tests/test_file_operations.py` covers nested 555, 333 over 000, and a symlink inside, which goes to the link and not its target. The guarantee holds for a tree that is not changed during the walk. I did not check a race with a writer during the walk, where `Path.chmod` would follow a link swapped in.

Reviewer: haiku-xhigh

### [NOTE] Production code uses `assert` to enforce an invariant

`assert review is not None` relies on `check_unattended_round` having raised for a missing review. Python strips asserts under `-O`, which would turn a broken invariant into an `AttributeError` on `review.id`. An explicit guard that raises a domain error would be more robust.

Reviewer: haiku

### [NOTE] Single-argument `Generator[None]` requires Python 3.13 or later

The project's pyright configuration targets Python 3.12. The one-argument form `Generator[None]` depends on PEP 696 type-parameter defaults, which arrived in 3.13. Use `Generator[None, None, None]` to match the 3.12 target, or confirm the project's effective target.

Reviewer: haiku

### Run Digest

- Response length: 7608 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 53
- Tokens — prompt / cached / cache write / completion / reasoning: 2632342 / 2359129 / 273177 / 100146 / not computed
- Duration: 428.9 s
- Cost: $0.45
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
