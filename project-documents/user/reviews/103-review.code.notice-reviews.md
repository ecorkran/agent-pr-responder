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
reviewedSha: f1c3f95db8351a298dfa86b8f0812c39fb9b6061
reviewedBlob: 596da9db34869a87a41b8eb651f2e558aede1aa6
reviewedBlobCurrent: false
revision_number: 2
injected: []
filesRead:
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/watch/watch_loop.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/github_open_pull_requests.py"
  - "src/review_agent/round/check_unattended_round.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/writer.py"
  - "pyproject.toml"
  - "src/review_agent/round/answered_review.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/watch/decide_watch.py"
searches:
  - "list_files src/review_agent/process* in ."
  - "list_files tests/fixtures/**/open-pull-requests-page-*.json in ."
  - "list_files tests/fixtures/**/viewer.json in ."
  - "grep run_round\\(|close_crashed_round\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep strftime|TIME_FORMAT|%Y-%m-%d in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep \"repositories\"|'repositories'|repositories\\. in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep class CommandRunner|def run\\(|except |raise Command|GH_ENV_OVERRIDES = in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep head_after|class Round\\b|class RoundRecordLookup|review_submitted_at in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round_record.py"
  - "grep HostPort in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/round_record/*.py in ."
  - "grep head_after|head_before|review_submitted_at|class Round\\(|class RoundRecordLookup in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round_record"
  - "grep head_after in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep def answered_review|def read_brings_review|def pushes_bring_review in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files {.github/workflows/*,.pre-commit-config.yaml,pyproject.toml,ruff.toml,.gitignore} in ."
  - "grep .{89,} in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep .{89,} in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files .github/**/*.yml in ."
  - "grep submitted_at|created_at in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/port"
  - "grep D1|D4|D5|page|cap|bound|MAX_PAGES in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/103-slice.notice-reviews.md"
  - "grep submittedAt|submitted_at|createdAt in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep PAGE_SIZE|MAX_PAGES in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep \\{\\} if|fields = |def _list_argv in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep REVIEWER|REVIEW_ID in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/load/*.py in ."
  - "list_files .github/** in ."
turns: 51
promptTokens: 2683599
cachedTokens: 2443863
cacheWriteTokens: 239698
completionTokens: 109638
durationSeconds: 469.0
costUsd: 0.435451
runId: run-20261201-p6-005fa949
squadronVersion: 0.24.45
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "Open-pull-request listing fails the whole host above 1,000 pull requests"
    location: "src/review_agent/host/github_open_pull_requests.py:43"
  - id: F002
    severity: note
    category: documentation-drift
    summary: "`close_crashed_round` docstring gives the wrong moment for the head"
    location: "src/review_agent/round/short_runs.py:19"
  - id: F003
    severity: note
    category: consistency-rot
    summary: "The new query's field builder differs from the existing one"
    location: "src/review_agent/host/github_open_pull_requests.py:33"
  - id: F004
    severity: pass
    category: correctness
    summary: "Watcher refusals follow the same order as `run_round`"
    location: "src/review_agent/watch/decide_watch.py:24"
  - id: F005
    severity: pass
    category: error-handling-observability
    summary: "The watcher's error boundary catches what the layers below raise"
    location: "src/review_agent/watch/watcher.py:117"
  - id: F006
    severity: note
    category: consistency-rot
    summary: "Loop variable `held` names a pull-request reference, not a host"
    location: "tests/support/pull_request_hosts.py#add"
  - id: F007
    severity: note
    category: error-handling-observability
    summary: "Retry branch in `_remove_directory` logs a warning and does not log the exception"
    location: "src/review_agent/workspace/file_operations.py#_remove_directory"
  - id: F008
    severity: note
    category: architectural-decay
    summary: "Imports in `github.py` may be unused after the read path moved to `read_call`"
    location: "src/review_agent/host/github.py"
---

# Review: code — slice 103

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 6 findings | $0.4018 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 3 findings | $0.0336 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | performance-resource | CONCERN | src/review_agent/watch/watcher.py:127 | Operator identity is re-fetched for every pull request on every poll |

## Findings

### [CONCERN] Open-pull-request listing fails the whole host above 1,000 pull requests

`read_pages` stops at `MAX_PAGES = 10` (`src/review_agent/host/gh_calls.py:21`, raised at `:112`). The listing is `viewer.pullRequests`, which covers every repository the operator has on the host, not only the configured ones. Each page holds `PAGE_SIZE = 100` (`src/review_agent/host/github.py:58`). Past 1,000 open pull requests, `read_open_pull_requests` raises `HostError`, `Watcher._list_hosts` marks the whole host failed, and no configured pull request on that host is examined on any poll, however few of them are configured. The failure is logged on every poll, so it is not silent. D1 says one read per host "gives the same pull requests as a read per configured repository", which holds only below this cap. Suggested fix: scope the query to the configured repositories (for example, a search with `repo:` qualifiers), or record the ceiling in D1 and name the account-wide effect in the error message.

Reviewer: haiku-xhigh

### [NOTE] `close_crashed_round` docstring gives the wrong moment for the head

The docstring says "The head is read at closing, so it can also be a commit a person pushed after the kill." The head `run_round` passes is `context.pull_request.head_sha` (`src/review_agent/round/run_round.py:92`). `read_round_context` read it at the start of the same run (`run_round.py:76`), not at closing. The behavior is correct; the sentence should say the head is the one this run read at its start.

Reviewer: haiku-xhigh

### [NOTE] The new query's field builder differs from the existing one

`fields = {} if cursor is None else {"cursor": cursor}` builds the argument dict differently from `GitHubHost._list_argv` (`src/review_agent/host/github.py:274-276`), which starts from a dict and adds `cursor` when it is set. Two shapes for the same thing is the drift the rules warn about. An empty `{}` in a conditional may also infer as partially unknown under pyright strict. I could not run pyright to check. Align it with `_list_argv`.

Reviewer: haiku-xhigh

### [PASS] Watcher refusals follow the same order as `run_round`

`decide_watch` checks the crashed round first, then the unattended refusals, and catches only `RoundRefusedError` (`decide_watch.py:24-40`). `run_round` makes the same checks in the same order (`run_round.py:78-98`), using the same inputs as `_examine`. `tests/test_decide_watch_after_run.py` covers agreement after a run.

Reviewer: haiku-xhigh

### [PASS] The watcher's error boundary catches what the layers below raise

`_attend` and `_list_hosts` catch `ReviewAgentError`. The layers below wrap their OS errors into it: `load_config` wraps read and parse failures into `ConfigError` (`src/review_agent/config/load.py:30-46`), and the subprocess runner wraps a failed start into `CommandStartError` (`src/review_agent/process/subprocess_runner.py:85-87`). A missing `gh` or an unreadable configuration therefore fails one poll rather than ending the process. Other exception types still end the process, as D4 says.

Reviewer: haiku-xhigh

### [NOTE] Loop variable `held` names a pull-request reference, not a host

In `PullRequestHosts.add`, `any(held.number == ref.number for held in self.held)` iterates the dict's keys, which are `PullRequestRef`s. The same class uses `held` for a `RecordingHost` in `list_open_pull_requests` (`for ref, held in self.held.items()`). The code is correct, but the name is misleading. Renaming the loop variable to `known` or `taken_ref` would remove the inconsistency.

Reviewer: haiku

### [NOTE] Retry branch in `_remove_directory` logs a warning and does not log the exception

The `except OSError` branch logs at WARNING with the error text, restores permissions, and retries `shutil.rmtree`. It does not swallow the error: if the retry fails, the `OSError` propagates to `remove_tree`, which wraps it in `WorkspaceError`. The inline comment explains the branch, so it fits rule (b). If the retry succeeds, the warning is the only trace of the original failure. That is an acceptable choice, but it is worth confirming it matches the project's logging expectations.

Reviewer: haiku

### [NOTE] Imports in `github.py` may be unused after the read path moved to `read_call`

The diff removes `_read`'s direct use of `GH_TIMEOUT_SECONDS`, `gh_env()` and `read_response`, and leaves their imports in place. If nothing else in this file uses them, the linter's unused-import rule (F401) will flag them, and CI will fail. I could not check the rest of the file, so this is unverified. Running `ruff check` on this file will settle it.

Reviewer: haiku

### Run Digest

- Response length: 5248 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 51
- Tokens — prompt / cached / cache write / completion / reasoning: 2683599 / 2443863 / 239698 / 109638 / not computed
- Duration: 469.0 s
- Cost: $0.44
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
