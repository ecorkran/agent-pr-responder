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
reviewedSha: efd46e0265bc9c6e9144bed08a42e6bb96d254b6
reviewedBlob: 9024a9835e7ae1c92d6e7de994a0b8ba29889fc7
reviewedBlobCurrent: true
revision_number: 1
injected: []
filesRead:
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/watch/watch_loop.py"
  - "src/review_agent/watch/decide_watch.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/round/check_unattended_round.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/round/answered_review.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/target.py"
  - "pyproject.toml"
  - "project-documents/user/reviews/103-review.code.notice-reviews.md"
  - "project-documents/user/slices/103-slice.notice-reviews.md"
  - "src/review_agent/config/repository_config.py"
searches:
  - "grep (?i)slice.103|open pull requests|list_open_pull_requests in /Users/manta/source/repos/manta/agent-kit"
  - "grep %Y-%m-%dT%H:%M:%SZ|TIME_FORMAT in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep D1|D2|D4|D5|D6|D7 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/103-slice.notice-reviews.md"
  - "grep PAGE_SIZE\\s*=|class TargetError|class ReviewAgentError|def parse_pull_request_url|strftime|isoformat in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep load|pytest|markers|testpaths in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/*.{yml,yaml} in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^ in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github.py"
  - "list_files .github/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .pre-commit-config.yaml in /Users/manta/source/repos/manta/agent-kit"
  - "grep load in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/103-slice.notice-reviews.md"
  - "grep (?i)load test|tests/load|load-test|latency|throughput in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/103-tasks.notice-reviews.md"
  - "grep READ_CALL|WRITE_CALL in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep \\{\\} if |\\[\\] if  in /Users/manta/source/repos/manta/agent-kit"
  - "grep round_limit|crashed_round_age_seconds|\\[watch\\] in /Users/manta/source/repos/manta/agent-kit"
  - "grep UTC|datetime in /Users/manta/source/repos/manta/agent-kit/src/review_agent/findings_report.py"
  - "grep read_pages\\(|def read_open_pull_requests|_checked_url\\(|logger\\.exception in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github_open_pull_requests.py"
  - "grep pytestmark|geteuid in /Users/manta/source/repos/manta/agent-kit/tests/test_file_operations.py"
  - "grep test_review_submitted_at_the_same_time|test_record_with_no_review_named|def test_review_older_than in /Users/manta/source/repos/manta/agent-kit/tests/test_check_unattended_round.py"
turns: 40
promptTokens: 1697302
cachedTokens: 1469971
cacheWriteTokens: 227305
completionTokens: 91749
durationSeconds: 399.2
costUsd: 0.385216
runId: run-20261201-p6-005fa949
squadronVersion: 0.24.45
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "A review already answered can become due again"
    location: "src/review_agent/round/check_unattended_round.py:33-39"
  - id: F002
    severity: concern
    category: type-contract-debt
    summary: "`decide_watch` uses `assert` to narrow an optional that production code relies on"
    location: "src/review_agent/watch/decide_watch.py#decide_watch"
  - id: F003
    severity: note
    category: performance-resource
    summary: "The 1,000-pull-request listing cap stops every configured pull request on that host"
    location: "src/review_agent/host/github_open_pull_requests.py:43"
  - id: F004
    severity: note
    category: type-contract-debt
    summary: "An `assert` enforces an invariant in production code"
    location: "src/review_agent/watch/decide_watch.py:41"
  - id: F005
    severity: note
    category: test-debt
    summary: "The read-only removal tests are skipped under root"
    location: "tests/test_file_operations.py:12"
  - id: F006
    severity: pass
    category: correctness
    summary: "The `READ_CALL` import removal left no dangling use"
    location: "src/review_agent/host/github.py:17"
  - id: F007
    severity: pass
    category: correctness
    summary: "The `remove_tree` retry walks without following links, and fixes modes before listing"
    location: "src/review_agent/workspace/file_operations.py:54-70"
  - id: F008
    severity: pass
    category: error-handling-observability
    summary: "The per-host and per-pull-request handlers are the documented process boundary"
    location: "src/review_agent/watch/watcher.py:86-121"
  - id: F009
    severity: note
    category: type-contract-debt
    summary: "`update` is typed `dict[str, object]`, which weakens the type checker's view of the record update"
    location: "src/review_agent/round/short_runs.py#close_crashed_round"
  - id: F010
    severity: note
    category: architectural-decay
    summary: "Imports in `github.py` may be left unused after the refactor"
    location: "src/review_agent/host/github.py"
  - id: F011
    severity: note
    category: test-debt
    summary: "The load test asserts on wall-clock time, which can be flaky in CI"
    location: "tests/load/test_open_pull_requests_load.py"
  - id: F012
    severity: note
    category: test-debt
    summary: "`test_help_lists_watch` asserts only that the substring \"watch\" appears"
    location: "tests/test_cli_watch.py#test_help_lists_watch"
---

# Review: code — slice 103

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 9 findings | $0.3589 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 8 findings | $0.0263 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | documentation-drift | CONCERN | src/review_agent/round/run_round.py:57-59 | The `run_round` docstring says "never after a hand-off", which the code does not do |
| haiku-xhigh | test-debt | CONCERN | src/review_agent/watch/watcher.py\#Watcher.poll | The watcher's poll has no load test |
| haiku | architectural-decay | CONCERN | src/review_agent/watch/watcher.py\#Watcher._examine | The watcher re-implements the unattended gate that `run_round` already runs |
| haiku | test-debt | CONCERN | tests/test_github_open_pull_requests.py | Tests load two fixture files that the diff does not add |
| haiku | documentation-drift | CONCERN | src/review_agent/round/short_runs.py\#close_crashed_round | `close_crashed_round` docstring does not match where the head comes from |

## Findings

### [CONCERN] A review already answered can become due again

`_is_due` implements D2 as written: the review must not be the one the last round names, and its `submitted_at` must not be earlier than the latest one the record names. When the last round names no review, the first test is `last.review_id != review.id` (`record_facts.py:27-28`), which holds for any review. The second test then passes for a review an earlier round already answered, because its timestamp equals the maximum and `>=` admits equality.

Scenario: reviewers A and B. Round 1 answers A's review PRR_1. A is removed from the configuration. B has no review, so a person's `respond` runs round 2 with no review, on B's unanswered threads. A is added back. The next watcher poll runs a round on PRR_1 and prints `review PRR_1 by A`. That round probably finds nothing to answer, but it is still recorded and counts toward `round_limit`. No test in `tests/test_check_unattended_round.py` covers a same-id review named by an earlier round. The fix is to also refuse when `review.id` appears in any round of the record. If the current behaviour is intended, D2's wording should say so.

Reviewer: haiku-xhigh

### [CONCERN] `decide_watch` uses `assert` to narrow an optional that production code relies on

After the `try` block, the code runs `assert review is not None` and then reads `review.id` and `review.author_login`. The invariant holds only because `check_unattended_round` raises when `review` is None. Assertions are stripped under `python -O`, and then a None review becomes an `AttributeError` instead of an explicit refusal. Narrow the type with an explicit guard that raises a `RoundRefusedError` or an explicit error, rather than relying on an assert.

Reviewer: haiku

### [NOTE] The 1,000-pull-request listing cap stops every configured pull request on that host

The listing is account-wide (`viewer.pullRequests(states: OPEN)`), so it counts every open pull request the operator has on that host, in any repository. `read_pages` raises once it passes `MAX_PAGES` (`gh_calls.py:112`; `MAX_PAGES = 10` at `gh_calls.py:21`, `PAGE_SIZE = 100` at `github.py:58`). `_list_hosts` then marks the host failed (`watcher.py:93-97`), so no configured pull request on that host is examined on any poll, and the error is logged on every poll. D1 accepts an account-wide listing but does not mention this cap. Either document the limit in D1 or decide on a fallback.

Reviewer: haiku-xhigh

### [NOTE] An `assert` enforces an invariant in production code

`assert review is not None` relies on `check_unattended_round` having raised for a missing review. Pyright cannot see that, because the function returns `None`. Under `python -O` the assert is stripped, and the failure becomes an `AttributeError` on `review.id`. Have `check_unattended_round` return the due review as `SubmittedReview`, so the type flows, or raise an explicit error here.

Reviewer: haiku-xhigh

### [NOTE] The read-only removal tests are skipped under root

`pytestmark` skips every `remove_tree` test when `os.geteuid() == 0`, because root ignores file modes. Under root the D6 path never runs. `tests/test_workspace_read_only.py` has the same skip. Nothing in the repo shows the suite running as a non-root user. Run these tests as non-root wherever CI runs, or make the skip visible in the output.

Reviewer: haiku-xhigh

### [PASS] The `READ_CALL` import removal left no dangling use

The earlier review's concern (`103-review.code`, F001) is resolved. `github.py` now imports only `WRITE_CALL`, and a search finds no `READ_CALL` in the file. The read path goes through `read_call` in `gh_calls.py`.

Reviewer: haiku-xhigh

### [PASS] The `remove_tree` retry walks without following links, and fixes modes before listing

`_restore_owner_permissions` calls `chmod` before `scandir` on each directory. It collects only entries where `is_dir(follow_symlinks=False)` holds. `remove_tree` rejects a symlink root before this runs. `tests/test_file_operations.py` covers 555-over-555, 333-over-000, a link to a file, and a link to a directory. In the link tests, the target is left unchanged.

Reviewer: haiku-xhigh

### [PASS] The per-host and per-pull-request handlers are the documented process boundary

`_list_hosts` and `_attend` catch only `ReviewAgentError`, log with `logger.exception`, and mark the poll failed. Each has the comment D4 requires. `KeyboardInterrupt` and programming errors are not caught, so they still end the process.

Reviewer: haiku-xhigh

### [NOTE] `update` is typed `dict[str, object]`, which weakens the type checker's view of the record update

Pydantic's `model_copy(update=...)` accepts a loose dict, so the value types are not checked against `Round`. A typed `TypedDict`, or a direct construction of the updated `Round`, would let pyright catch a misspelled field.

Reviewer: haiku

### [NOTE] Imports in `github.py` may be left unused after the refactor

`_read` now delegates to `read_call`. The diff removes `READ_CALL` from this file's imports. `read_response` and `GH_TIMEOUT_SECONDS` are still imported. If other methods in this file do not use them, ruff's F401 check fails. I could not check the rest of the file.

Reviewer: haiku

### [NOTE] The load test asserts on wall-clock time, which can be flaky in CI

`test_max_pages_of_open_pull_requests_within_bound` fails when `elapsed >= 2.0` seconds. On a loaded CI runner that can fail without any regression. Consider a generous bound, or a bound checked on a relative baseline.

Reviewer: haiku

### [NOTE] `test_help_lists_watch` asserts only that the substring "watch" appears

The word "watch" appears in the help text for almost any reason, so the assertion is weak. Asserting on the command's own line in the help listing would catch a missing command.

Reviewer: haiku

### Run Digest

- Response length: 7064 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 40
- Tokens — prompt / cached / cache write / completion / reasoning: 1697302 / 1469971 / 227305 / 91749 / not computed
- Duration: 399.2 s
- Cost: $0.39
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
